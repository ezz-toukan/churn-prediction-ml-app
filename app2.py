from flask import Flask, render_template, request
import joblib
import pandas as pd
from database import init_db, save_prediction, get_all_predictions

app = Flask(__name__)

init_db()
model = joblib.load('churn_pipeline.joblib')

BEST_THRESHOLD = 0.51

def get_tenure_group(tenure):
    if tenure <= 12:
        return 'New'
    elif tenure <= 36:
        return 'Mid'
    else:
        return 'Loyal'

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    error = None

    if request.method == 'POST':
        try:
            customer_id = request.form.get('customer_id', '').strip()
            tenure = int(request.form.get('tenure', 0))
            monthly_charges = float(request.form.get('MonthlyCharges', 0))
            total_charges_raw = request.form.get('TotalCharges', '').strip()
            total_charges = float(total_charges_raw) if total_charges_raw else tenure * monthly_charges
            senior_citizen = int(request.form.get('SeniorCitizen', 0))

            input_data = {
                'gender': request.form.get('gender', 'Female'),
                'SeniorCitizen': senior_citizen,
                'Partner': request.form.get('Partner', 'No'),
                'Dependents': request.form.get('Dependents', 'No'),
                'tenure': tenure,
                'InternetService': request.form.get('InternetService', 'Fiber optic'),
                'OnlineSecurity': request.form.get('OnlineSecurity', 'No'),
                'OnlineBackup': request.form.get('OnlineBackup', 'No'),
                'DeviceProtection': request.form.get('DeviceProtection', 'No'),
                'TechSupport': request.form.get('TechSupport', 'No'),
                'Contract': request.form.get('Contract', 'Month-to-month'),
                'PaperlessBilling': request.form.get('PaperlessBilling', 'No'),
                'PaymentMethod': request.form.get('PaymentMethod', 'Electronic check'),
                'MonthlyCharges': monthly_charges,
                'TotalCharges': total_charges
            }

            avg_monthly = total_charges / (tenure + 1)
            charge_diff = monthly_charges - avg_monthly
            tenure_group = get_tenure_group(tenure)
            service_cols = ['OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport']
            num_services = sum(1 for col in service_cols if input_data[col] == 'Yes')

            input_data['avg_monthly'] = avg_monthly
            input_data['charge_diff'] = charge_diff
            input_data['tenure_group'] = tenure_group
            input_data['num_services'] = num_services

            df_input = pd.DataFrame([input_data])
            prob = float(model.predict_proba(df_input)[0, 1])
            pred = 1 if prob >= BEST_THRESHOLD else 0

            save_prediction(
                tenure=tenure,
                monthly_charges=monthly_charges,
                total_charges=total_charges,
                contract=input_data['Contract'],
                internet_service=input_data['InternetService'],
                prob=round(prob, 4),
                pred=pred,
                customer_id=customer_id
            )

            result = {
                'prediction': pred,
                'probability': round(prob * 100, 1),
                'label': 'High Risk (Likely to Churn)' if pred == 1 else 'Low Risk (Likely to Stay)'
            }

        except Exception as e:
            error = f"Error during prediction: {str(e)}"

    return render_template('index.html', result=result, error=error)

@app.route('/history')
def history():
    predictions = get_all_predictions()
    return render_template('history.html', predictions=predictions)

if __name__ == '__main__':
    app.run(debug=True)







