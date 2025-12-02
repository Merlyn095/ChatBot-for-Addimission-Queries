from flask import Flask, request, jsonify
from flask_cors import CORS
from textblob import TextBlob  # For spell correction

app = Flask(__name__)
CORS(app)  # Enable CORS to allow requests from the frontend

# Define keywords for each category
category_keywords = {
    "greetings": ["hello", "hi", "hii"],
    "leave taking": ["bye", "goodbye"],
    "gratitude": ["thank you", "thanks", "thank you so much", "really thank you"],
    "documents": ["document", "documents needed for admission", "what things i need for admission", "things need to be submitted?"],
    "admission process": ["admission", "apply", "process", "how to apply", "apply for admission", "application"],
    "eligibility": ["eligibility", "criteria", "requirements", "who can apply", "qualification", "eligible"],
    "course_fees": ["fees", "course fees", "fee structure","course fee","fee"],
    "deadline": ["deadline", "last date", "apply before", "final date", "submit by"],
    "scholarships": ["scholarships", "financial aid", "scholarship", "grant", "awards"],
    "courses":["courses offered","available courses","courses","course"],
    "hostel_fees":["hostel fee","hostel","hostel fees"],
    "transportation":["transport","transportation fees","transportation","transportation fee"]
}

# Responses for each category
responses = {
    "greetings": "Hello! What would you like to ask me?",
    "leave taking": "Bye! Have a nice day :)",
    "gratitude": "You're welcome! You can ask me if you need any further help.",
    # "admission process": "The admission process involves filling out an application form, submitting required documents, and attending an interview.",
    # "eligibility": "Eligibility depends on the program. Please provide details about the course you're interested in.",
    "course_fees": "cse-3,40,000\naiml-2,65,000\ncse-ai =2,65,000\ncse-ds = 2,65,000\nece=1,90,000\nme=1,50,000\neee-1,50,000\ncivil-1,50,000",
    # "deadline": "The admission deadline is June 30th for the upcoming academic year.",
    # "scholarships": "We offer scholarships based on academic performance and financial need. Please contact the admissions office for more details.",
    "hostel_fees":"rent + mess (BITM campus) - 75,000 (p.a)",
    "transportation":"transportation fee for day scholars: 14,000 (p.a)"
}

# Default document response
default_documents = [
    "The candidate after getting allotment of seat through CET/COMED-K/Management he/she has to approach the Admission Section complete the admission formalities with the following;\n",
    "1) Allotment letter\n",
    "2) Original SSLC/SSC/10th/PUC/12th Marks Card and Transfer Certificate\n",
    "3) Original Study and Conduct Certificate\n",
    "4) Original Caste Certificate / Income Certificate, if applicable\n",
    "5) Original Migration Certificate, if applicable\n",
    "6) Two sets of photo copies of all the above along with 8 passport size photos, College Fees, as applicable.\n",
    "7) The candidate will be allotted a section, either in Chemistry Group or Physics Group and the same is notified on the Notice Board at the beginning of the semester\n",
    "8)The sections allotted to the students have to be followed and no change of sections is allowed under any circumstances.\n"
]
eligibility_criteria=[
    "Students who have passed Karnataka 2nd PUC/ 12th Std,/ 10+2 / Intermediate or equivalent exam with Physics & Mathematics along with Chemistry/ Computer Science /Biology and any other optional subject with English as one of the languages of study and should have obtained a minimum of 45% marks.\n",
    "For SC/ST & other backward classes of Karnataka students only, the minimum marks is   40% in aggregate in the optional subjects in the qualifying examination, irrespective of marks obtained in the Common Entrance Test / Comed-K/ AIEEE."
]
courses_offered=[
    "1) computer science engineering\n",
    "2) electronics and communication engineering\n",
    "3) mechanical engineering\n",
    "4) electrical and electronics engineering\n",
    "5) civil engineering\n",
    "6) artificial intelligence and machine learning engineering\n",
    "7) computer science engineering(Data Science)\n",
    "8) computer science engineering(Artificial Intelligence)\n"
]


# Function to predict the category and return a response based on keywords
def get_response(user_query):
    # Correct spelling mistakes using TextBlob
    corrected_query = str(TextBlob(user_query).correct())  # Spell correction

    # Check for matching keywords
    for category, keywords in category_keywords.items():
        for keyword in keywords:
            if keyword.lower() in corrected_query.lower():  # Case-insensitive matching
                if category == "documents":
                    return "The documents required for admission are:\n\n" + "\n".join(default_documents)
                elif category == "eligibility":
                    return "The eligibility criteria is:\n\n" + "\n".join(eligibility_criteria)
                elif category == "courses":
                    return "The courses offered are:\n\n" + "\n".join(courses_offered)
                else:
                    return responses.get(category, "I'm sorry, I can only answer queries related to admissions.")


    # If no keyword is found, return a default message
    return "I'm sorry, I didn't understand your question. Can you please ask about admissions, eligibility, fees, deadlines, or scholarships?"

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message", "")

    # Get the response
    response = get_response(user_input)

    return jsonify({"reply": response})

if __name__ == '__main__':
    app.run(debug=True)
