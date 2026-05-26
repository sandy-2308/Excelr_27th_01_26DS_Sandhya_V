{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "b94e6132-6ed1-4d0a-9a4b-01ea0e4543be",
   "metadata": {},
   "outputs": [],
   "source": [
    "import streamlit as st\n",
    "import numpy as np\n",
    "import pickle\n",
    "\n",
    "# Load trained model\n",
    "model = pickle.load(open(\"diabetes_model.pkl\", \"rb\"))\n",
    "\n",
    "st.title(\"Diabetes Prediction App\")\n",
    "\n",
    "st.subheader(\"Enter Patient Details\")\n",
    "\n",
    "pregnancies = st.number_input(\"Pregnancies\", min_value=0)\n",
    "glucose = st.number_input(\"Glucose\", min_value=0)\n",
    "bloodpressure = st.number_input(\"Blood Pressure\", min_value=0)\n",
    "skinthickness = st.number_input(\"Skin Thickness\", min_value=0)\n",
    "insulin = st.number_input(\"Insulin\", min_value=0)\n",
    "bmi = st.number_input(\"BMI\", min_value=0.0)\n",
    "dpf = st.number_input(\"Diabetes Pedigree Function\", min_value=0.0)\n",
    "age = st.number_input(\"Age\", min_value=0)\n",
    "\n",
    "if st.button(\"Predict\"):\n",
    "\n",
    "    input_data = np.array([[pregnancies, glucose, bloodpressure,\n",
    "                            skinthickness, insulin, bmi, dpf, age]])\n",
    "\n",
    "    prediction = model.predict(input_data)\n",
    "\n",
    "    if prediction[0] == 1:\n",
    "        st.error(\"⚠️ The person is likely to have Diabetes\")\n",
    "    else:\n",
    "        st.success(\"✅ The person is not likely to have Diabetes\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
