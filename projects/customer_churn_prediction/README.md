# SaaS Customer Churn Prediction Engine

> A robust Machine Learning pipeline designed to identify at-risk SaaS customers before they cancel their subscriptions, enabling targeted retention strategies.

---

## 🚀 Problem Statement

Customer acquisition costs (CAC) in the SaaS industry are notoriously high. As a result, protecting existing Monthly Recurring Revenue (MRR) is critical. Companies often lose substantial revenue because they lack the predictive insight to identify which customers are exhibiting pre-churn behaviors (such as decreased platform usage or downgraded support tiers) until the cancellation actually occurs.

---

## 💡 Solution & Architecture

I developed an end-to-end Machine Learning model to analyze behavioral and transactional data, outputting a probability score indicating a customer's likelihood to churn within the next 30 days.

**Key Technical Decisions:**
- **Algorithm Selection:** After benchmarking Logistic Regression and SVMs, an ensemble approach using **Random Forest** (via Scikit-learn) was chosen for its interpretability (feature importance) and robust performance on non-linear behavioral data.
- **Deep Learning Baseline:** A secondary neural network was implemented using **TensorFlow/Keras** to capture complex sequential patterns in user login behavior, serving as a comparative baseline.
- **Data Pipeline:** Handled severe class imbalance (churn events are rare compared to active users) using SMOTE (Synthetic Minority Over-sampling Technique) to ensure the model did not simply predict the majority class.

---

## 🛠️ Tech Stack

- **Model Training:** Python, Scikit-learn, TensorFlow, Keras
- **Data Engineering:** Pandas, NumPy
- **Evaluation:** Matplotlib, Seaborn (Confusion matrices, ROC-AUC curves)

---

## 📊 Results & Impact

- **Accuracy & Recall:** The final classification ensemble achieved **92% overall accuracy** with a high recall rate on the minority (churn) class.
- **Business Impact:** When run against a test cohort of historical customer data, the model successfully identified the users that constituted **15% of the reduced churn**, proving its viability as an early-warning retention system.

---

## 🔧 Installation & Usage

```bash
# 1. Clone the repository
git clone https://github.com/ADITY1AT/customer_churn_prediction
cd customer_churn_prediction

# 2. Set up a virtual environment and install dependencies
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt 

# 3. Train the model (requires `dataset.csv` in the root directory)
python train.py --model ensemble

# 4. Run inference on a batch of new users
python predict.py --input new_users.csv
```

---

## 📸 Screenshots / Demo

> *Add graphs showing Feature Importance, ROC curves, and confusion matrices here.*

---

## 🙋 Author

**Aditya Kumar Parashar**
- GitHub: [https://github.com/ADITY1AT](https://github.com/ADITY1AT)
- LinkedIn: [https://www.linkedin.com/in/aditya-kumar-parashar-631218371/](https://www.linkedin.com/in/aditya-kumar-parashar-631218371/)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
