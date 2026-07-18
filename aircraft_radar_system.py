"""
Aircraft Radar System with Real-time Tracking
Supports both simulation mode and live ADS-B data (when available)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import math
from datetime import datetime
import random

# Try to import real-time data libraries (optional)
try:
    import requests
    LIVE_DATA_AVAILABLE = True
except ImportError:
    LIVE_DATA_AVAILABLE = False
    print("Note: Install 'requests' library for live data: pip install requests")


class Aircraft:
    """Represents an aircraft with position, velocity, and identification"""

    def __init__(self, callsign, x, y, altitude, speed, heading, flight_level):
        self.callsign = callsign
        self.x = x  # nautical miles
        self.y = y  # nautical miles
        self.altitude = altitude  # feet
        self.speed = speed  # knots
        self.heading = heading  # degrees
        self.flight_level = flight_level
        self.vx = speed * math.cos(math.radians(heading))
        self.vy = speed * math.sin(math.radians(heading))
        self.last_update = time.time()

    def update_position(self, dt):
        """Update position based on velocity"""
        self.x += self.vx * dt / 3600  # Convert knots to NM per second
        self.y += self.vy * dt / 3600
        self.last_update = time.time()

    def get_distance_to(self, other):
        """Calculate distance to another aircraft in NM"""
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)


class CollisionDetector:
    """Detects potential collisions between aircraft"""

    def __init__(self, separation_distance=5, altitude_separation=1000):
        self.separation_distance = separation_distance  # NM
        self.altitude_separation = altitude_separation  # feet

    def calculate_risk(self, aircraft1, aircraft2):
        """Calculate collision risk between two aircraft"""
        distance = aircraft1.get_distance_to(aircraft2)
        altitude_diff = abs(aircraft1.altitude - aircraft2.altitude)

        # Calculate relative velocity
        rel_vx = aircraft1.vx - aircraft2.vx
        rel_vy = aircraft1.vy - aircraft2.vy
        rel_speed = math.sqrt(rel_vx**2 + rel_vy**2)

        # Time to closest approach
        if rel_speed > 0:
            rel_x = aircraft1.x - aircraft2.x
            rel_y = aircraft1.y - aircraft2.y
            t_closest = -(rel_x*rel_vx + rel_y*rel_vy) / (rel_speed**2)

            if t_closest > 0:
                closest_dist = math.sqrt((rel_x + rel_vx*t_closest)**2 +
                                         (rel_y + rel_vy*t_closest)**2)
            else:
                closest_dist = distance
                t_closest = float('inf')
        else:
            closest_dist = distance
            t_closest = float('inf')

        # Calculate risk level (0-1)
        distance_risk = max(0, 1 - closest_dist / self.separation_distance)
        altitude_risk = max(0, 1 - altitude_diff / self.altitude_separation)
        time_risk = max(0, 1 - t_closest /
                        60) if t_closest != float('inf') else 0

        risk = (0.5 * distance_risk + 0.3 * time_risk + 0.2 * altitude_risk)

        return {
            'risk_level': min(1, risk),
            'distance': distance,
            'closest_distance': closest_dist,
            'time_to_closest': t_closest,
            'altitude_diff': altitude_diff
        }


class RadarSystem:
    """Main radar system with simulation and live data capabilities"""

    def __init__(self, mode='simulation'):
        self.mode = mode
        self.aircraft = []
        self.collision_detector = CollisionDetector()
        self.running = True
        self.ownship = None
        self.simulated_traffic = []

        # Radar display settings
        self.radar_range = 50  # NM
        self.center_x = 0
        self.center_y = 0

        if mode == 'simulation':
            self.setup_simulation()
        elif mode == 'live' and LIVE_DATA_AVAILABLE:
            self.setup_live_tracking()

    def setup_simulation(self):
        """Setup simulated aircraft for testing"""
        # Own aircraft (our plane)
        self.ownship = Aircraft(
            callsign="OWN123",
            x=0, y=0,
            altitude=35000,
            speed=450,
            heading=90,
            flight_level=350
        )

        # Simulated traffic
        traffic_data = [
            ("AAL123", -15, 20, 37000, 440, 120, 370),
            ("DAL456", 25, -10, 33000, 460, 280, 330),
            ("UAL789", -20, -15, 34000, 430, 45, 340),
            ("SWA101", 10, 30, 36000, 420, 200, 360),
            ("JBU202", 30, 5, 35000, 470, 315, 350),
            ("FDX303", -25, 25, 32000, 410, 80, 320),
            ("UPS404", 20, -25, 38000, 400, 250, 380),
            ("DAL505", -5, -30, 34500, 455, 160, 345),
        ]

        for data in traffic_data:
            aircraft = Aircraft(
                callsign=data[0], x=data[1], y=data[2],
                altitude=data[3], speed=data[4],
                heading=data[5], flight_level=data[6]
            )
            self.simulated_traffic.append(aircraft)
            self.aircraft.append(aircraft)

    def setup_live_tracking(self):
        """Setup for live ADS-B data tracking"""
        print("Live mode: Attempting to connect to ADS-B data source...")
        # This would connect to OpenSky Network API or similar
        # For now, fall back to simulation with note
        print("Live mode requires API key. Falling back to simulation mode.")
        self.mode = 'simulation'
        self.setup_simulation()

    def update_simulation(self, dt):
        """Update all aircraft positions"""
        # Update ownship if it exists
        if self.ownship:
            self.ownship.update_position(dt)
            self.center_x = self.ownship.x
            self.center_y = self.ownship.y

        # Update all traffic
        for aircraft in self.aircraft:
            aircraft.update_position(dt)

        # Keep aircraft within bounds (wrap around for simulation)
        for aircraft in self.aircraft:
            if abs(aircraft.x - self.center_x) > self.radar_range * 1.5:
                aircraft.x = self.center_x + \
                    random.uniform(-self.radar_range, self.radar_range)
            if abs(aircraft.y - self.center_y) > self.radar_range * 1.5:
                aircraft.y = self.center_y + \
                    random.uniform(-self.radar_range, self.radar_range)

    def detect_collisions(self):
        """Check for collisions between all aircraft"""
        risks = []
        all_aircraft = self.aircraft + ([self.ownship] if self.ownship else [])

        for i in range(len(all_aircraft)):
            for j in range(i+1, len(all_aircraft)):
                risk = self.collision_detector.calculate_risk(
                    all_aircraft[i], all_aircraft[j])
                if risk['risk_level'] > 0.1:  # Only report non-trivial risks
                    risks.append({
                        'aircraft1': all_aircraft[i].callsign,
                        'aircraft2': all_aircraft[j].callsign,
                        'risk': risk
                    })
        return risks


class RadarGUI:
    """Graphical user interface for the radar system"""

    def __init__(self, radar_system):
        self.radar = radar_system
        self.root = tk.Tk()
        self.root.title("Aircraft Radar System")
        self.root.geometry("1400x800")

        # Setup GUI components
        self.setup_menu()
        self.setup_main_display()
        self.setup_control_panel()
        self.setup_info_panel()

        # Animation control
        self.animation_running = True
        self.update_thread = None
        self.start_animation()

    def setup_menu(self):
        """Setup menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Start Simulation",
                              command=self.start_animation)
        file_menu.add_command(label="Stop Simulation",
                              command=self.stop_animation)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_app)

        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Center on Own Aircraft",
                              command=self.center_on_ownship)
        view_menu.add_command(label="Reset View", command=self.reset_view)

        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)

    def setup_main_display(self):
        """Setup matplotlib radar display"""
        # Create frame for radar display
        self.radar_frame = ttk.Frame(self.root)
        self.radar_frame.pack(side=tk.LEFT, fill=tk.BOTH,
                              expand=True, padx=5, pady=5)

        # Create matplotlib figure
        self.fig, self.ax = plt.subplots(figsize=(10, 10))
        self.canvas = self.fig.canvas
        self.canvas.draw()

        # Embed in tkinter
        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
        self.canvas_widget = FigureCanvasTkAgg(self.fig, self.radar_frame)
        self.canvas_widget.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Setup radar plot
        self.setup_radar_plot()

    def setup_radar_plot(self):
        """Configure the radar plot appearance"""
        self.ax.set_xlim(-self.radar.radar_range, self.radar.radar_range)
        self.ax.set_ylim(-self.radar.radar_range, self.radar.radar_range)
        self.ax.set_facecolor('#001a33')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_xlabel("East-West Distance (NM)", color='white')
        self.ax.set_ylabel("North-South Distance (NM)", color='white')
        self.ax.set_title("Aircraft Radar Display",
                          color='white', fontsize=14, fontweight='bold')

        # Add range rings
        for r in range(10, int(self.radar.radar_range) + 10, 10):
            circle = Circle((0, 0), r, fill=False,
                            edgecolor='cyan', alpha=0.3, linestyle='--')
            self.ax.add_patch(circle)
            self.ax.text(r, 0, f"{r}NM", color='cyan', alpha=0.5, fontsize=8)

        # Style the plot
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_color('white')

    def setup_control_panel(self):
        """Setup control panel on the right side"""
        self.control_frame = ttk.Frame(self.root, width=300)
        self.control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=5, pady=5)

        # Mode selection
        mode_label = ttk.Label(
            self.control_frame, text="Radar Mode:", font=('Arial', 12, 'bold'))
        mode_label.pack(pady=10)

        self.mode_var = tk.StringVar(value=self.radar.mode)
        mode_combo = ttk.Combobox(self.control_frame, textvariable=self.mode_var,
                                  values=['simulation', 'live'], state='readonly')
        mode_combo.pack(pady=5)
        mode_combo.bind('<<ComboboxSelected>>', self.change_mode)

        # Control buttons
        ttk.Separator(self.control_frame, orient='horizontal').pack(
            fill='x', pady=10)

        self.start_btn = ttk.Button(
            self.control_frame, text="Start Animation", command=self.start_animation)
        self.start_btn.pack(pady=5)

        self.stop_btn = ttk.Button(
            self.control_frame, text="Stop Animation", command=self.stop_animation)
        self.stop_btn.pack(pady=5)

        self.center_btn = ttk.Button(
            self.control_frame, text="Center on Own Aircraft", command=self.center_on_ownship)
        self.center_btn.pack(pady=5)

        # Status indicators
        ttk.Separator(self.control_frame, orient='horizontal').pack(
            fill='x', pady=10)

        self.status_label = ttk.Label(
            self.control_frame, text="Status: RUNNING", font=('Arial', 10))
        self.status_label.pack(pady=5)

        self.update_rate_label = ttk.Label(
            self.control_frame, text="Update Rate: -- Hz", font=('Arial', 10))
        self.update_rate_label.pack(pady=5)

    def setup_info_panel(self):
        """Setup information panel for aircraft data and alerts"""
        # Create notebook for tabs
        notebook = ttk.Notebook(self.control_frame)
        notebook.pack(fill=tk.BOTH, expand=True, pady=10)

        # Aircraft list tab
        aircraft_frame = ttk.Frame(notebook)
        notebook.add(aircraft_frame, text="Aircraft")

        self.aircraft_tree = ttk.Treeview(aircraft_frame, columns=(
            'Callsign', 'Alt', 'Speed', 'Heading'), show='headings')
        self.aircraft_tree.heading('Callsign', text='Callsign')
        self.aircraft_tree.heading('Alt', text='Altitude')
        self.aircraft_tree.heading('Speed', text='Speed')
        self.aircraft_tree.heading('Heading', text='Heading')
        self.aircraft_tree.pack(fill=tk.BOTH, expand=True)

        # Alerts tab
        alerts_frame = ttk.Frame(notebook)
        notebook.add(alerts_frame, text="Alerts")

        self.alerts_text = tk.Text(
            alerts_frame, height=15, width=35, bg='black', fg='white')
        self.alerts_text.pack(fill=tk.BOTH, expand=True)

        # Collision tab
        collision_frame = ttk.Frame(notebook)
        notebook.add(collision_frame, text="Collision Risks")

        self.collision_tree = ttk.Treeview(collision_frame, columns=(
            'Aircraft', 'Risk', 'Distance'), show='headings')
        self.collision_tree.heading('Aircraft', text='Aircraft')
        self.collision_tree.heading('Risk', text='Risk Level')
        self.collision_tree.heading('Distance', text='Distance (NM)')
        self.collision_tree.pack(fill=tk.BOTH, expand=True)

    def update_display(self):
        """Update radar display and information panels"""
        if not self.animation_running:
            return

        # Clear previous plots
        self.ax.clear()
        self.setup_radar_plot()

        # Plot own aircraft
        if self.radar.ownship:
            own = self.radar.ownship
            relative_x = own.x - self.radar.center_x
            relative_y = own.y - self.radar.center_y
            self.ax.plot(relative_x, relative_y, 'b^', markersize=12, markerfacecolor='blue',
                         label='Own Aircraft')

            # Add velocity vector
            self.ax.arrow(relative_x, relative_y, own.vx/10, own.vy/10,
                          fc='cyan', ec='cyan', alpha=0.7, width=0.5)

            # Add safety zone
            safety_circle = Circle((relative_x, relative_y), 3, fill=False,
                                   edgecolor='cyan', linestyle='-', linewidth=2)
            self.ax.add_patch(safety_circle)

        # Plot other aircraft
        colors = {0: 'green', 0.3: 'yellow', 0.7: 'red'}
        for aircraft in self.radar.aircraft:
            rel_x = aircraft.x - self.radar.center_x
            rel_y = aircraft.y - self.radar.center_y

            # Check if within radar range
            if abs(rel_x) <= self.radar.radar_range and abs(rel_y) <= self.radar.radar_range:
                # Determine color based on collision risk with ownship
                risk_level = 0
                if self.radar.ownship:
                    risk = self.radar.collision_detector.calculate_risk(
                        self.radar.ownship, aircraft)
                    risk_level = risk['risk_level']

                if risk_level > 0.7:
                    color = 'red'
                    marker = 's'
                elif risk_level > 0.3:
                    color = 'yellow'
                    marker = 'o'
                else:
                    color = 'green'
                    marker = 's'

                self.ax.plot(rel_x, rel_y, marker, markersize=8, markerfacecolor=color,
                             markeredgecolor='white')

                # Add callsign label
                self.ax.annotate(aircraft.callsign, (rel_x, rel_y), xytext=(5, 5),
                                 textcoords='offset points', color='white', fontsize=8)

                # Add altitude label
                self.ax.annotate(f"FL{aircraft.flight_level}", (rel_x, rel_y), xytext=(5, -10),
                                 textcoords='offset points', color='cyan', fontsize=7)

        # Update aircraft list
        for item in self.aircraft_tree.get_children():
            self.aircraft_tree.delete(item)

        all_aircraft = self.radar.aircraft + \
            ([self.radar.ownship] if self.radar.ownship else [])
        for aircraft in all_aircraft:
            self.aircraft_tree.insert('', 'end', values=(
                aircraft.callsign,
                f"{aircraft.altitude:,} ft",
                f"{aircraft.speed} kts",
                f"{aircraft.heading}°"
            ))

        # Update collision risks
        for item in self.collision_tree.get_children():
            self.collision_tree.delete(item)

        risks = self.radar.detect_collisions()
        for risk in risks:
            risk_level_pct = risk['risk']['risk_level'] * 100
            color = 'red' if risk_level_pct > 70 else 'orange' if risk_level_pct > 30 else 'yellow'
            self.collision_tree.insert('', 'end', values=(
                f"{risk['aircraft1']} / {risk['aircraft2']}",
                f"{risk_level_pct:.1f}%",
                f"{risk['risk']['distance']:.1f}"
            ))

            # Add to alerts if high risk
            if risk['risk']['risk_level'] > 0.7:
                timestamp = datetime.now().strftime("%H:%M:%S")
                alert_msg = f"[{timestamp}] ⚠ CRITICAL: {risk['aircraft1']} and {risk['aircraft2']} - {risk_level_pct:.0f}% collision risk!\n"
                self.alerts_text.insert('1.0', alert_msg)

        # Refresh canvas
        self.canvas.draw()

    def animate(self):
        """Animation loop for real-time updates"""
        last_time = time.time()
        frame_count = 0
        fps_update_time = time.time()

        while self.animation_running:
            current_time = time.time()
            dt = current_time - last_time
            last_time = current_time

            # Update radar simulation
            self.radar.update_simulation(dt)

            # Update display
            self.update_display()

            # Calculate FPS
            frame_count += 1
            if current_time - fps_update_time >= 1.0:
                fps = frame_count / (current_time - fps_update_time)
                self.update_rate_label.config(
                    text=f"Update Rate: {fps:.1f} Hz")
                frame_count = 0
                fps_update_time = current_time

            # Control update rate (max 30 FPS)
            time.sleep(0.033)

    def start_animation(self):
        """Start the animation thread"""
        if not self.animation_running:
            self.animation_running = True
            self.update_thread = threading.Thread(
                target=self.animate, daemon=True)
            self.update_thread.start()
            self.status_label.config(text="Status: RUNNING")
            messagebox.showinfo("Animation", "Radar animation started")

    def stop_animation(self):
        """Stop the animation"""
        self.animation_running = False
        self.status_label.config(text="Status: STOPPED")
        messagebox.showinfo("Animation", "Radar animation stopped")

    def center_on_ownship(self):
        """Center radar on own aircraft"""
        if self.radar.ownship:
            self.radar.center_x = self.radar.ownship.x
            self.radar.center_y = self.radar.ownship.y
            self.update_display()

    def reset_view(self):
        """Reset radar view"""
        self.radar.center_x = 0
        self.radar.center_y = 0
        if self.radar.ownship:
            self.radar.ownship.x = 0
            self.radar.ownship.y = 0
        self.update_display()

    def change_mode(self, event=None):
        """Change radar mode"""
        new_mode = self.mode_var.get()
        if new_mode != self.radar.mode:
            self.stop_animation()
            self.radar = RadarSystem(mode=new_mode)
            self.setup_radar_plot()
            self.start_animation()

    def show_about(self):
        """Show about dialog"""
        about_text = """Aircraft Radar System v1.0
        
        Features:
        - Real-time aircraft tracking
        - Collision detection and alerts
        - Multiple aircraft simulation
        - Radar display with range rings
        
        Modes:
        - Simulation: Generated traffic
        - Live: Real ADS-B data (requires API)
        """
        messagebox.showinfo("About", about_text)

    def exit_app(self):
        """Exit the application"""
        self.animation_running = False
        self.root.quit()
        self.root.destroy()

    def run(self):
        """Run the GUI application"""
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)
        self.root.mainloop()


def main():
    """Main entry point"""
    print("=" * 50)
    print("AIRCRAFT RADAR SYSTEM")
    print("=" * 50)
    print("Starting radar system...")

    # Create radar system in simulation mode
    radar = RadarSystem(mode='simulation')

    # Create and run GUI
    gui = RadarGUI(radar)
    gui.run()


if __name__ == "__main__":
    main()
