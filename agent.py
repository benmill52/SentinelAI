def analyze_event(detection, image_path):
    # This function acts as the AI decision-making layer

    confidence = detection.get("confidence", 0)

    # Determine severity based on confidence
    if confidence >= 0.8:
        severity = "HIGH"
        cause = "Strong fire/smoke detection"
        action = "Immediate evacuation and emergency response"
    elif confidence >= 0.6:
        severity = "MEDIUM"
        cause = "Possible fire/smoke detected"
        action = "Investigate area and stay alert"
    else:
        severity = "LOW"
        cause = "Weak or uncertain detection"
        action = "Monitor situation"

    return {
        "severity": severity,
        "cause": cause,
        "action": action,
        "image": image_path
    }