
import os
import cv2
from dotenv import load_dotenv
from inference_sdk import InferenceHTTPClient
from waste_classifier import recommend_bin
from voice_assistant import speak_trilingual


# Load API key
load_dotenv()
api_key = os.getenv("ROBOFLOW_API_KEY")

if not api_key:
    raise ValueError("Roboflow API key missing in .env")


# Connect to Roboflow
client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key=api_key
)

WORKSPACE = "bens-workspace-me8fm"
WORKFLOW = "waste-material-detection-prototype-1796911439919"


# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Cannot access webcam. Check camera connection.")

print("Webcam started!")
print("Press SPACE to capture and detect.")
print("Press Q to quit.")


try:
    while True:

        ret, frame = cap.read()

        if not ret:
            print("Cannot read webcam frame.")
            break

        cv2.putText(
            frame,
            "SPACE: Detect | Q: Quit",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.imshow("Smart Waste Assistant", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

        elif key == 32:  # SPACE

            print("\nSending image to Roboflow...")

            try:
                result = client.run_workflow(
                    workspace_name=WORKSPACE,
                    workflow_id=WORKFLOW,
                    images={"image": frame},
                    use_cache=False
                )

                detections = result[0].get(
                    "predictions", {}
                ).get("predictions", [])

                if not detections:
                    print("No objects detected.")

                    speak_trilingual(
                        "No objects detected. Please try again."
                    )
                    continue

                for detection in detections:

                    # Get detected material
                    material = detection.get("class", "unknown")

                    # Get bin recommendation
                    recommendation = recommend_bin(material)

                    bin_name = recommendation["bin"]
                    instruction = recommendation["instruction"]

                    # Display results
                    print("\n------------------------------")
                    print("SMART WASTE ASSISTANT")
                    print("------------------------------")
                    print("Detected Material:", material)
                    print("Recommended Bin:", bin_name)
                    print("Instruction:", instruction)
                    print("------------------------------")

                    # Trilingual voice announcement
                    speak_trilingual(material)

            except Exception as e:
                print("Roboflow processing error:", e)

                speak_trilingual(
                    "Sorry, an error occurred while processing the image."
                )

finally:
    cap.release()
    cv2.destroyAllWindows()
    print("Webcam closed.")
