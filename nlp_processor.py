import re
import os
import json
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=GEMINI_API_KEY)


def extract_structure(text):
    """
    Convert a process description into structured flowchart JSON using Gemini 3.6.
    Falls back to rule-based parsing if Gemini fails.
    """

    try:
        prompt = f"""
You are a flowchart parser.

Convert the following process into a JSON array.

Rules:
- Each step must contain:
  - id
  - text
  - type ("process" or "decision")
- Decision nodes must include:
  - yes
  - no
- Process nodes may include:
  - next
- Return ONLY valid JSON. Do not include markdown.

Process:
{text}
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        result = response.text.strip()
        result = result.replace("```json", "").replace("```", "").strip()

        return json.loads(result)

    except Exception as e:
        print(f"Gemini failed ({e}). Using rule-based parser.")

    # ---------- Rule-based fallback ----------

    sentences = [s.strip() for s in re.split(r"\.|\n", text) if s.strip()]

    steps = []
    step_id = 1
    i = 0
    last_process_id = None

    while i < len(sentences):

        original = sentences[i]
        sentence = original.lower()

        # IF condition
        if sentence.startswith("if "):

            decision = {
                "id": step_id,
                "text": original,
                "type": "decision"
            }

            yes_step = {
                "id": step_id + 1,
                "text": original.split(",", 1)[1].strip() if "," in original else "Proceed",
                "type": "process"
            }

            decision["yes"] = yes_step["id"]

            if i + 1 < len(sentences) and sentences[i + 1].lower().startswith("otherwise"):

                no_step = {
                    "id": step_id + 2,
                    "text": sentences[i + 1][9:].strip(),
                    "type": "process"
                }

                decision["no"] = no_step["id"]

                steps.extend([decision, yes_step, no_step])

                last_process_id = no_step["id"]

                step_id += 3
                i += 2

            else:

                decision["no"] = step_id + 2

                steps.extend([decision, yes_step])

                last_process_id = yes_step["id"]

                step_id += 2
                i += 1

        # WHILE loop
        elif sentence.startswith("while "):

            decision = {
                "id": step_id,
                "text": original,
                "type": "decision"
            }

            action = {
                "id": step_id + 1,
                "text": original.split(",", 1)[1].strip() if "," in original else "Repeat action",
                "type": "process",
                "next": step_id
            }

            decision["yes"] = action["id"]
            decision["no"] = step_id + 2

            steps.extend([decision, action])

            last_process_id = None

            step_id += 2
            i += 1

        # UNTIL loop
        elif " until " in sentence:

            parts = original.split("until")

            action = {
                "id": step_id,
                "text": parts[0].strip(),
                "type": "process"
            }

            decision = {
                "id": step_id + 1,
                "text": "Until " + parts[1].strip(),
                "type": "decision"
            }

            action["next"] = decision["id"]

            decision["no"] = action["id"]
            decision["yes"] = step_id + 2

            steps.extend([action, decision])

            last_process_id = decision["id"]

            step_id += 2
            i += 1

        # Normal process
        else:

            step = {
                "id": step_id,
                "text": original,
                "type": "process"
            }

            if last_process_id:
                for s in steps:
                    if (
                        s["id"] == last_process_id
                        and s["type"] == "process"
                        and "next" not in s
                    ):
                        s["next"] = step_id

            steps.append(step)

            last_process_id = step_id

            step_id += 1
            i += 1

    return steps