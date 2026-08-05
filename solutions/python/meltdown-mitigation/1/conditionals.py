def is_criticality_balanced(temperature, neutrons_emitted):
    return (
        temperature < 800
        and neutrons_emitted > 500
        and temperature * neutrons_emitted < 500000
    )

def reactor_efficiency(voltage, current, theoretical_max_power):
    efficiency = (voltage * current / theoretical_max_power) * 100

    if efficiency >= 80:
        return "green"

    elif efficiency >= 60:
        return "orange"

    elif efficiency >= 30:
        return "red"

    else:
        return "black"

def fail_safe(temprature, neutrons_produced_per_second, threshold):
    value = temprature * neutrons_produced_per_second

    if value < threshold * 0.9:
        return "LOW"

    elif value <= threshold * 1.1:
        return "NORMAL"
        
    else:
        return "DANGER"