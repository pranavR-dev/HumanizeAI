import json
import sys

from humanizer import humanize_text


def main():
    try:
        # Read input from Node.js
        data = json.load(sys.stdin)

        if not isinstance(data, dict):
            raise ValueError("Invalid input format.")

        text = data.get("text")

        # Process the text
        result = humanize_text(text)

        # Return JSON response
        print(json.dumps({
            "success": True,
            "humanizedText": result
        }, ensure_ascii=False))

    except json.JSONDecodeError:
        print(json.dumps({
            "success": False,
            "error": "Invalid JSON input."
        }))

    except (TypeError, ValueError) as error:
        print(json.dumps({
            "success": False,
            "error": str(error)
        }))

    except Exception:
        print(json.dumps({
            "success": False,
            "error": "An unexpected error occurred."
        }))


if __name__ == "__main__":
    main()