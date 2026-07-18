"""
AI-Enhanced ATC Communication System
Python Implementation - Fixed for Windows Console
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import re
import random
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
from enum import Enum
import sys

# Fix for Windows console Unicode issues
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Configure matplotlib for better display
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 10
plt.rcParams['font.family'] = 'sans-serif'


class WeatherType(Enum):
    CLEAR = "clear"
    STORM = "storm"
    HIGH_TRAFFIC = "highTraffic"
    MEDIUM_TRAFFIC = "mediumTraffic"


@dataclass
class SystemConfig:
    """System configuration data structure"""
    system_name: str = "AI-Enhanced ATC System"
    version: str = "1.0"
    speech_models: List[str] = field(default_factory=lambda:
                                     ['noiseReduction', 'accentNormalization', 'translation'])
    validation_rules: Dict = field(default_factory=lambda: {
        'altitudeRange': [0, 500],
        'headingRange': [0, 359],
        'speedRange': [100, 600]
    })


@dataclass
class ValidatedInstructions:
    """Validated ATC instructions"""
    altitude: Optional[float] = None
    heading: Optional[float] = None
    speed: Optional[float] = None
    is_valid: bool = True


@dataclass
class AIRecommendations:
    """AI-generated recommendations"""
    optimal_altitude: Optional[float] = None
    reason: Optional[str] = None
    route_update: Optional[str] = None
    fuel_savings: Optional[float] = None
    optimal_speed: Optional[float] = None
    speed_reason: Optional[str] = None


@dataclass
class Scenario:
    """Test scenario data structure"""
    name: str
    weather: str
    traffic: str
    atc_message: str


@dataclass
class PerformanceMetrics:
    """Performance metrics before and after AI assistance"""
    translation_accuracy: float
    pilot_workload: float
    fuel_efficiency: float
    error_rate: float


@dataclass
class PerformanceComparison:
    """Comparison of metrics before and after AI"""
    before: PerformanceMetrics
    after: PerformanceMetrics
    improvements: Dict[str, float]


def initialize_system() -> SystemConfig:
    """Initialize system configuration"""
    return SystemConfig()


def add_communication_noise(message: str, weather_type: str) -> str:
    """
    Simulate different types of communication noise

    Args:
        message: Original ATC message
        weather_type: Weather condition affecting noise level

    Returns:
        Noisy message string
    """
    # Determine noise level based on weather
    noise_level = {
        'storm': 0.4,
        'highTraffic': 0.3,
        'medium': 0.2,
        'clear': 0.1
    }.get(weather_type, 0.1)

    # Simple noise simulation (character replacement)
    noisy = list(message)
    if random.random() < noise_level and len(noisy) > 0:
        noise_idx = random.randint(0, len(noisy) - 1)
        # Random uppercase letter
        noisy[noise_idx] = chr(random.randint(65, 90))

    return ''.join(noisy)


def ai_speech_recognition(noisy_message: str) -> str:
    """
    AI-based speech recognition with accent normalization

    Args:
        noisy_message: Input message with potential noise

    Returns:
        Processed and normalized message
    """
    # Normalize common variations
    processed = noisy_message.lower()

    # Correct common misrecognitions
    corrections = [
        ('desend', 'descend'), ('clime', 'climb'), ('heding', 'heading'),
        ('mainten', 'maintain'), ('fl3 20', 'fl320'), ('fl28 0', 'fl280'),
        ('desend', 'descend'), ('asennd', 'ascend'), ('lefel', 'level'),
        ('tree', 'three'), ('fife', 'five'), ('niner', 'nine')
    ]

    for wrong, correct in corrections:
        processed = processed.replace(wrong, correct)

    return processed.strip()


def validate_atc_instructions(processed_message: str) -> ValidatedInstructions:
    """
    Extract and validate ATC instructions

    Args:
        processed_message: Cleaned ATC message

    Returns:
        ValidatedInstructions object with extracted values
    """
    instructions = ValidatedInstructions()

    # Extract altitude (FLxxx pattern)
    fl_pattern = r'FL(\d+)'
    fl_match = re.search(fl_pattern, processed_message)
    if fl_match:
        altitude = float(fl_match.group(1))
        if 0 <= altitude <= 500:
            instructions.altitude = altitude
        else:
            instructions.is_valid = False

    # Extract heading
    heading_pattern = r'heading\s+(\d+)'
    heading_match = re.search(heading_pattern, processed_message)
    if heading_match:
        heading = float(heading_match.group(1))
        if 0 <= heading <= 359:
            instructions.heading = heading
        else:
            instructions.is_valid = False

    # Extract speed
    speed_pattern = r'speed\s+(\d+)'
    speed_match = re.search(speed_pattern, processed_message)
    if speed_match:
        speed = float(speed_match.group(1))
        if 100 <= speed <= 600:
            instructions.speed = speed
        else:
            instructions.is_valid = False

    return instructions


def generate_ai_recommendations(instructions: ValidatedInstructions,
                                scenario: Scenario) -> AIRecommendations:
    """
    Generate AI recommendations based on weather and traffic

    Args:
        instructions: Validated ATC instructions
        scenario: Current scenario data

    Returns:
        AIRecommendations object
    """
    recommendations = AIRecommendations()

    # Altitude optimization
    if instructions.altitude is not None:
        if scenario.weather == 'storm':
            recommendations.optimal_altitude = instructions.altitude + 20
            recommendations.reason = 'Weather avoidance - turbulence expected at lower levels'
        else:
            recommendations.optimal_altitude = instructions.altitude
            recommendations.reason = 'Standard altitude maintained'

    # Fuel efficiency suggestion
    if scenario.traffic == 'high':
        recommendations.route_update = 'Suggested deviation to avoid congestion'
        recommendations.fuel_savings = 0.08  # 8% fuel savings
    else:
        recommendations.route_update = 'Direct routing available'
        recommendations.fuel_savings = 0.05  # 5% fuel savings

    # Speed optimization
    if instructions.speed is not None:
        recommendations.optimal_speed = instructions.speed - 20
        recommendations.speed_reason = 'Reduced speed for fuel efficiency'

    return recommendations


def simulate_flight_with_optimization():
    """Simulate flight with navigation optimization"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('Navigation Optimization Dashboard',
                 fontsize=14, fontweight='bold')

    # Generate flight path data
    waypoints = np.arange(1, 11)
    original_route = np.cumsum(np.concatenate(([0], np.random.rand(9) * 50)))
    optimized_route = original_route * 0.92  # 8% shorter

    # Plot routes
    ax1.plot(waypoints, original_route, 'b-o', linewidth=2,
             markersize=8, label='Original Route')
    ax1.plot(waypoints, optimized_route, 'g-s', linewidth=2,
             markersize=8, label='AI-Optimized Route')
    ax1.fill_between(waypoints, original_route, optimized_route,
                     alpha=0.3, color='lightgreen', label='Fuel Savings Area')
    ax1.set_xlabel('Waypoint Sequence')
    ax1.set_ylabel('Distance (NM)')
    ax1.set_title('Route Optimization Comparison')
    ax1.legend(loc='best')
    ax1.grid(True, alpha=0.3)

    # Fuel efficiency metrics
    fuel_data = [100, 92, 85, 88, 78]  # Fuel consumption index
    scenarios_labels = ['Normal', 'Weather', 'Traffic', 'Accent', 'Combined']
    bars = ax2.bar(scenarios_labels, fuel_data,
                   color='steelblue', edgecolor='navy')
    ax2.set_ylabel('Fuel Consumption Index')
    ax2.set_title('Fuel Efficiency by Scenario')
    ax2.grid(True, alpha=0.3, axis='y')

    # Add value labels on bars
    for bar, value in zip(bars, fuel_data):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{value}', ha='center', va='bottom', fontweight='bold')

    # Add annotation
    fig.text(0.15, 0.85, f'Average Fuel Savings: {8.5:.1f}%',
             bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7),
             fontsize=12, fontweight='bold')

    plt.tight_layout()
    plt.show()


def display_cockpit_interface():
    """Create interactive cockpit UI visualization"""
    fig = plt.figure(figsize=(12, 8))
    fig.patch.set_facecolor('#1a1a2e')
    fig.suptitle('AI-Enhanced Cockpit Interface', fontsize=16,
                 fontweight='bold', color='white')

    # ATC Commands Panel
    ax_atc = plt.axes([0.02, 0.55, 0.3, 0.4])
    ax_atc.set_facecolor('#1e1e2f')
    ax_atc.set_title('ATC Commands', color='white',
                     fontweight='bold', fontsize=12)
    ax_atc.axis('off')
    ax_atc.text(0.1, 0.7, 'FL320 Set\nHeading 280 Confirmed',
                transform=ax_atc.transAxes, fontsize=14, fontweight='bold',
                color='#4caf50', verticalalignment='top')

    # AI Suggestions Panel
    ax_ai = plt.axes([0.35, 0.55, 0.3, 0.4])
    ax_ai.set_facecolor('#1e1e2f')
    ax_ai.set_title('AI Suggestions', color='white',
                    fontweight='bold', fontsize=12)
    ax_ai.axis('off')
    ax_ai.text(0.1, 0.7, 'Optimal Altitude: FL340\nRoute Update: Save 5% Fuel',
               transform=ax_ai.transAxes, fontsize=14, fontweight='bold',
               color='#ffc107', verticalalignment='top')

    # Navigation Display (Radar View)
    ax_nav = plt.axes([0.68, 0.55, 0.3, 0.4])
    ax_nav.set_facecolor('#1a1a2e')
    ax_nav.set_title('Active Navigation (Radar View)',
                     color='white', fontweight='bold')

    theta = np.linspace(0, 2*np.pi, 100)
    r = 0.8 + 0.1 * np.sin(5 * theta)
    x = r * np.cos(theta)
    y = r * np.sin(theta)

    ax_nav.plot(x, y, 'cyan', linewidth=2)
    ax_nav.set_aspect('equal')
    ax_nav.grid(True, alpha=0.3, color='white')
    ax_nav.set_xlabel('East-West (NM)', color='white')
    ax_nav.set_ylabel('North-South (NM)', color='white')
    ax_nav.tick_params(colors='white')

    # System Status Panel
    ax_status = plt.axes([0.02, 0.08, 0.96, 0.42])
    ax_status.set_facecolor('#1e1e2f')
    ax_status.set_title('System Status & Performance Metrics', color='white',
                        fontweight='bold', fontsize=12)
    ax_status.axis('off')

    metrics = [
        'Speech Recognition Accuracy: 94.2%',
        'Instruction Validation Rate: 98.7%',
        'Pilot Workload Reduction: 32%',
        'Fuel Efficiency Improvement: 8.5%',
        'Route Optimization Time: 0.3s'
    ]

    for i, metric in enumerate(metrics):
        ax_status.text(0.02, 0.85 - i*0.12, metric,
                       transform=ax_status.transAxes, fontsize=11,
                       color='white', verticalalignment='top')

    # Status button indicator
    rect = Rectangle((0.75, 0.05), 0.2, 0.15,
                     facecolor='#4caf50', edgecolor='white', linewidth=2)
    ax_status.add_patch(rect)
    ax_status.text(0.85, 0.125, 'SYSTEM ACTIVE',
                   transform=ax_status.transAxes, fontsize=12,
                   fontweight='bold', color='white',
                   horizontalalignment='center', verticalalignment='center')

    plt.tight_layout()
    plt.show()


def compare_performance(results: List[Dict]) -> PerformanceComparison:
    """
    Compare performance metrics before and after AI assistance

    Args:
        results: List of scenario results

    Returns:
        PerformanceComparison object with metrics
    """
    # Before AI metrics (baseline)
    before = PerformanceMetrics(
        translation_accuracy=0.72,
        pilot_workload=85,
        fuel_efficiency=65,
        error_rate=0.15
    )

    # After AI metrics
    after = PerformanceMetrics(
        translation_accuracy=0.94,
        pilot_workload=58,
        fuel_efficiency=73,
        error_rate=0.06
    )

    # Calculate improvements
    improvements = {
        'accuracy_gain': (after.translation_accuracy - before.translation_accuracy) * 100,
        'workload_reduction': (before.pilot_workload - after.pilot_workload) / before.pilot_workload * 100,
        'efficiency_gain': (after.fuel_efficiency - before.fuel_efficiency) / before.fuel_efficiency * 100,
        'error_reduction': (before.error_rate - after.error_rate) / before.error_rate * 100
    }

    # Create visualization
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.suptitle('Performance Comparison: Before vs After AI',
                 fontsize=14, fontweight='bold')

    categories = ['Translation\nAccuracy',
                  'Pilot\nWorkload', 'Fuel\nEfficiency', 'Error\nRate']
    before_values = [before.translation_accuracy, before.pilot_workload/100,
                     before.fuel_efficiency/100, before.error_rate]
    after_values = [after.translation_accuracy, after.pilot_workload/100,
                    after.fuel_efficiency/100, after.error_rate]

    x = np.arange(len(categories))
    width = 0.35

    bars1 = ax.bar(x - width/2, before_values, width, label='Before AI Assistance',
                   color='#ff6b6b', edgecolor='darkred')
    bars2 = ax.bar(x + width/2, after_values, width, label='After AI Assistance',
                   color='#4ecdc4', edgecolor='darkcyan')

    ax.set_ylabel('Normalized Score (0-1)')
    ax.set_title('System Performance Metrics Comparison')
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3, axis='y')

    # Add improvement annotations
    for i, (before_val, after_val) in enumerate(zip(before_values, after_values)):
        improvement = (after_val - before_val) / before_val * 100
        y_pos = max(before_val, after_val) + 0.05
        ax.text(i, y_pos, f'{abs(improvement):.0f}% improvement',
                ha='center', va='bottom', fontsize=9, fontweight='bold')

    plt.tight_layout()
    plt.show()

    # Display summary
    print("\n=== Performance Summary ===")
    print(f"Translation Accuracy: +{improvements['accuracy_gain']:.1f}%")
    print(
        f"Pilot Workload Reduction: {improvements['workload_reduction']:.1f}%")
    print(f"Fuel Efficiency Gain: +{improvements['efficiency_gain']:.1f}%")
    print(f"Error Rate Reduction: {improvements['error_reduction']:.1f}%")

    return PerformanceComparison(before=before, after=after, improvements=improvements)


def generate_weather_data() -> Dict:
    """Generate simulated weather data"""
    waypoints = np.arange(1, 21)
    return {
        'waypoints': waypoints,
        'turbulence': 0.5 + 0.3 * np.sin(waypoints / 2),
        'wind_speed': 20 + 15 * np.cos(waypoints / 3),
        'visibility': 10 - 5 * np.abs(np.sin(waypoints / 4))
    }


def generate_traffic_data() -> Dict:
    """Generate simulated traffic data"""
    return {
        'density': 0.3 + 0.5 * np.random.rand(24),
        'congestion_zones': [5, 12, 18],
        'delay_factors': [1.0, 1.2, 1.15, 1.05, 0.95]
    }


def run_simulation():
    """Main simulation function"""
    print("=" * 50)
    print("AI-Enhanced ATC Communication System")
    print("=" * 50)
    print("Initializing system components...")

    # Initialize system
    system_config = initialize_system()

    # Define test scenarios
    scenarios = [
        Scenario('Normal Approach', 'clear', 'low',
                 'Descend to FL280, heading 180'),
        Scenario('High Traffic', 'clear', 'high',
                 'Maintain FL320, speed 280 knots'),
        Scenario('Adverse Weather', 'storm', 'medium',
                 'Divert to holding pattern, expect delay 15 minutes'),
        Scenario('Accented Speech', 'clear', 'low',
                 'Climb to FL350, direct to WAYPOINT ALPHA')
    ]

    results = []

    print("\n--- Simulating ATC Communications with Noise ---")

    for i, scenario in enumerate(scenarios, 1):
        print(f"\nScenario {i}: {scenario.name}")
        print("-" * 40)

        # Add noise to ATC message
        noisy_message = add_communication_noise(
            scenario.atc_message, scenario.weather)
        print(f"  Raw Input (noisy): \"{noisy_message}\"")

        # Process with AI speech recognition
        processed_message = ai_speech_recognition(noisy_message)
        print(f"  Processed: \"{processed_message}\"")

        # Validate and extract instructions
        validated_instructions = validate_atc_instructions(processed_message)

        if validated_instructions.is_valid:
            print(f"  [OK] Validated: FL={validated_instructions.altitude}, "
                  f"Heading={validated_instructions.heading}, "
                  f"Speed={validated_instructions.speed}")
        else:
            print("  [WARNING] Could not fully validate instructions")

        # Generate AI recommendations
        ai_recommendations = generate_ai_recommendations(
            validated_instructions, scenario)

        # Display AI recommendations
        if ai_recommendations.optimal_altitude:
            print(
                f"  AI Suggestion: Optimal altitude = FL{ai_recommendations.optimal_altitude:.0f}")
            print(f"    Reason: {ai_recommendations.reason}")
        if ai_recommendations.route_update:
            print(f"    Route: {ai_recommendations.route_update}")
            print(
                f"    Fuel savings: {ai_recommendations.fuel_savings*100:.0f}%")

        # Store results
        results.append({
            'scenario': scenario.name,
            'input': noisy_message,
            'processed': processed_message,
            'validated': validated_instructions,
            'recommendations': ai_recommendations
        })

    print("\n" + "=" * 50)
    print("Navigation Optimization")
    print("=" * 50)
    simulate_flight_with_optimization()

    print("\n" + "=" * 50)
    print("Launching Cockpit Interface")
    print("=" * 50)
    display_cockpit_interface()

    print("\n" + "=" * 50)
    print("Performance Comparison: Before vs After AI")
    print("=" * 50)
    compare_performance(results)

    print("\n" + "=" * 50)
    print("System Ready")
    print("=" * 50)
    print("AI-Enhanced ATC Communication System initialized successfully")
    print("Interactive displays have been created")
    print("\nPress Enter to close all figures...")
    plt.show(block=True)


if __name__ == "__main__":
    try:
        run_simulation()
    except KeyboardInterrupt:
        print("\n\nSimulation interrupted by user")
    except Exception as e:
        print(f"\nError occurred: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\nSimulation ended")
