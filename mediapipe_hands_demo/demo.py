# MediaPipe Hands + OpenCV — Tutorial Demo
# This tutorial-style script opens the webcam, runs MediaPipe Hands,
# draws 21 landmarks and connections, and shows a naive "Open / Closed-ish" label.
#
# Dependencies: pip install -r requirements.txt
# Quit: press 'q' in the window.

import cv2
import math
import mediapipe as mp

CAMERA_INDEX = 0  # Change to 1 or 2 if you have multiple cameras

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles

def hand_open_heuristic(landmarks, image_w, image_h):
    """
    Very simple openness heuristic:
    - Compute the mean distance from each fingertip to its MCP joint.
    - If the average is above a threshold (scaled by image size), assume "open".
    This is intentionally naive for a tutorial demo.
    """
    # Landmark indices from MediaPipe (for one hand):
    # Tips: 4 (thumb), 8 (index), 12 (middle), 16 (ring), 20 (pinky)
    # MCPs: 2 (thumb), 5 (index), 9 (middle), 13 (ring), 17 (pinky)
    tip_mcp_pairs = [(4,2), (8,5), (12,9), (16,13), (20,17)]
    dists = []
    for tip, mcp in tip_mcp_pairs:
        tx, ty = landmarks[tip].x * image_w, landmarks[tip].y * image_h
        mx, my = landmarks[mcp].x * image_w, landmarks[mcp].y * image_h
        dists.append(math.hypot(tx - mx, ty - my))
    avg = sum(dists)/len(dists)
    # Threshold chosen empirically; adjust for your camera resolutions.
    return "Open" if avg > min(image_w, image_h) * 0.08 else "Closed-ish"

def main():
    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    with mp_hands.Hands(
        model_complexity=0,
        max_num_hands=1,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as hands:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("Warning: Empty frame.")
                break

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            rgb.flags.writeable = False
            results = hands.process(rgb)

            # Drawing and label
            frame_h, frame_w = frame.shape[:2]
            label = ""
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(
                        frame,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                        mp_styles.get_default_hand_landmarks_style(),
                        mp_styles.get_default_hand_connections_style(),
                    )
                    label = hand_open_heuristic(hand_landmarks.landmark, frame_w, frame_h)

            if label:
                cv2.putText(frame, f"Gesture: {label}", (12, 36),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2, cv2.LINE_AA)

            cv2.imshow("MediaPipe Hands Tutorial Demo (press 'q' to quit)", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
