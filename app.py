
from flask import Flask, render_template, request, redirect, url_for
from simulator import SilentExecutionSimulator
from contextlib import redirect_stdout
from io import StringIO

app = Flask(__name__)

# Instance unique du moteur de simulation
simulator = SilentExecutionSimulator()

last_output = "Waiting for simulation..."
simulations_executed = 0
calculator_result = None


def get_dashboard_data():
    available, blocked = simulator.registry.count_files()

    return {
        "output": last_output,
        "available": available,
        "blocked": blocked,
        "total_files": len(simulator.registry.files),
        "simulation_count": simulations_executed,
        "event_count": len(simulator.logger.events),
        "files": simulator.registry.files,
        "events": list(reversed(simulator.logger.events)),
        "calculator_result": calculator_result
    }


@app.route("/")
def dashboard():
    return render_template("index.html", **get_dashboard_data())


@app.route("/run", methods=["POST"])
def run_simulation():
    global last_output, simulations_executed

    scenario = request.form.get("scenario")
    output = StringIO()

    try:
        with redirect_stdout(output):

            if scenario == "1":
                simulator.run_simulation(1)

            elif scenario == "2":
                simulator.run_simulation(2)

            elif scenario == "validation":
                simulator.run_validation_scenario()

            else:
                last_output = "Scénario invalide."
                return redirect(url_for("dashboard"))

        last_output = output.getvalue()
        simulations_executed += 1

    except Exception as error:
        last_output = f"Erreur pendant la simulation : {error}"

    return redirect(url_for("dashboard"))


@app.route("/calculate", methods=["POST"])
def calculate():
    global calculator_result

    try:
        num1 = float(request.form.get("num1"))
        num2 = float(request.form.get("num2"))
        operation = request.form.get("operation")

        if operation == "addition":
            result = num1 + num2
            symbol = "+"

        elif operation == "subtraction":
            result = num1 - num2
            symbol = "-"

        elif operation == "multiplication":
            result = num1 * num2
            symbol = "*"

        elif operation == "division":
            if num2 == 0:
                calculator_result = "Erreur : division par zéro impossible."
                return redirect(url_for("dashboard") + "#calculator")

            result = num1 / num2
            symbol = "/"

        else:
            calculator_result = "Opération invalide."
            return redirect(url_for("dashboard") + "#calculator")

        calculator_result = f"{num1} {symbol} {num2} = {result}"

    except (ValueError, TypeError):
        calculator_result = "Erreur : veuillez saisir deux nombres valides."

    return redirect(url_for("dashboard") + "#calculator")


if __name__ == "__main__":
    app.run(debug=False)
