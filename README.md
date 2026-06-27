Email Spam Classifier

About the Project

This is a simple machine learning project that checks whether an email or message is spam or not spam. The model is trained using a spam dataset and predicts the result based on the text entered by the user.

Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit

Project Files

* app.py - Main application file
* train_model.py - File used to train the model
* spam.csv - Dataset used for training
* model.pkl - Saved machine learning model
* vectorizer.pkl - Saved text vectorizer
* requirements.txt - List of required libraries

How to Run the Project

1. Install the required libraries:

pip install -r requirements.txt

2. Train the model:

python3 train_model.py

3. Run the application:

streamlit run app.py

Sample Input and Output

Input:
Congratulations! You won ₹50000. Click here to claim your prize.

Output:
Spam Email

Input:
Hello, can we meet tomorrow at 5 PM?

Output:
Not Spam

Future Improvements

* Add accuracy score
* Show spam probability
* Improve user interface
* Use advanced machine learning algorithms

Author

Ishwari Rupawate