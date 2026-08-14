from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import tempfile

from file_reader import read_csv
from column_detector import detect_columns
from return_analyzer import analyze_returns
from fraud_detector import detect_suspicious_returns
from ai_insights import generate_ai_insights
from risk_engine import calculate_product_risk
from root_cause_engine import analyze_root_causes
from recommendation_engine import generate_recommendations
from impact_simulator import calculate_impact


# ==========================================
# ENVIRONMENT
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

ENV_PATH = os.path.join(
    BASE_DIR,
    ".env"
)

load_dotenv(ENV_PATH)


# ==========================================
# FLASK APP
# ==========================================

app = Flask(__name__)

CORS(app)


# ==========================================
# HOME
# ==========================================

@app.route("/")
def home():

    return jsonify({
        "message": "ReturnIQ backend is running!"
    })


# ==========================================
# ANALYZE CSV
# ==========================================

@app.route("/analyze", methods=["POST"])
def analyze():

    # --------------------------------------
    # CHECK FILE
    # --------------------------------------

    if "file" not in request.files:

        return jsonify({
            "success": False,
            "error": "No CSV file uploaded."
        }), 400

    file = request.files["file"]

    if file.filename == "":

        return jsonify({
            "success": False,
            "error": "No file selected."
        }), 400

    if not file.filename.lower().endswith(".csv"):

        return jsonify({
            "success": False,
            "error": "Only CSV files are supported."
        }), 400

    temp_path = None

    try:

        # ==================================
        # 1. SAVE TEMPORARY CSV
        # ==================================

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".csv"
        ) as temp_file:

            file.save(temp_file.name)
            temp_path = temp_file.name


        # ==================================
        # 2. READ CSV
        # ==================================

        df = read_csv(temp_path)


        # ==================================
        # 3. DETECT COLUMNS
        # ==================================

        columns = detect_columns(df)


        # ==================================
        # 4. BASIC RETURN ANALYSIS
        # ==================================

        analysis = analyze_returns(
            df,
            columns
        )


        # ==================================
        # 5. DETECT SUSPICIOUS CUSTOMERS
        # ==================================

        suspicious_customers = detect_suspicious_returns(
            df,
            columns
        )


        # ==================================
        # 6. PRODUCT RISK ENGINE
        # ==================================

        product_risks = calculate_product_risk(
            df,
            columns
        )


        # ==================================
        # 7. ROOT CAUSE ANALYSIS
        # ==================================

        root_causes = analyze_root_causes(
            df,
            columns
        )


        # ==================================
        # 8. BUSINESS RECOMMENDATIONS
        # ==================================

        recommendations = generate_recommendations(
            analysis,
            product_risks,
            root_causes,
            suspicious_customers
        )


        # ==================================
        # 9. FINANCIAL IMPACT SIMULATOR
        # ==================================

        impact = calculate_impact(
            analysis,
            20
        )


        # ==================================
        # 10. AI INSIGHTS
        # ==================================

        try:

            insights = generate_ai_insights(
                analysis,
                suspicious_customers
            )

        except Exception as ai_error:

            print(
                "AI Insights unavailable:",
                ai_error
            )

            insights = (
                "AI insights are temporarily unavailable. "
                "All ReturnIQ analytics were generated successfully."
            )


        # ==================================
        # 11. FINAL RESPONSE
        # ==================================

        return jsonify({

            "success": True,

            "columns": columns,

            "analysis": analysis,

            "product_risks": product_risks,

            "root_causes": root_causes,

            "recommendations": recommendations,

            "impact": impact,

            "suspicious_customers": suspicious_customers,

            "ai_insights": insights

        })


    except Exception as e:

        return jsonify({

            "success": False,

            "error": str(e)

        }), 500


    finally:

        # ==================================
        # DELETE TEMPORARY FILE
        # ==================================

        if (
            temp_path
            and os.path.exists(temp_path)
        ):

            os.remove(temp_path)


# ==========================================
# START SERVER
# ==========================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )