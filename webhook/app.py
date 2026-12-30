from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

@app.route("/alert", methods=["POST"])
def receive_alert():
    data = request.json

    for alert in data.get("alerts", []):
        alert_name = alert.get("labels", {}).get("alertname")
        status = alert.get("status")

        if alert_name == "NginxDown" and status == "firing":
            print("NginxDown alert received. Triggering Ansible recovery.")

            result = subprocess.run(
                [
                    "ansible-playbook",
                    "/ansible/restart-nginx.yml"
                ],
                capture_output=True,
                text=True
            )

            print(result.stdout)
            print(result.stderr)

            if result.returncode != 0:
                return jsonify({"error": "Ansible recovery failed"}), 500

    return jsonify({"status": "Alert processed"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
