#This File will contain the information to be displayed in your portfolio

#CHANGE BELOW

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


profile_picture = os.path.join(BASE_DIR, "Images", "profile.jpeg")

about_me = "My name is Roda Augustin. I'm a Business Administration Student, with a love for the good things in life. "


#CHANGE BELOW (OPTIONAL)
linkedin_image_url = "https://content.linkedin.com/content/dam/me/business/en-us/amp/brand-site/v2/bg/LI-Bug.svg.original.svg"
github_image_url = "https://cdn-icons-png.flaticon.com/256/25/25231.png"
email_image_url = "https://logowik.com/content/uploads/images/513_email.jpg"

#CHANGE BELOW
my_linkedin_url = "https://www.linkedin.com/in/roda-augustin/"
my_github_url = "https://github.com/rodaaugustin"
my_email_address = "raugustin7@gatech.edu"


education_data ={
    'Degree': 'Bachelor of Science in Business Administration',
    'Institution': 'Georgia Institute of Technology',
    'Location': 'Atlanta, GA',
    'Graduation Date': '2029',
    'GPA': '4.0'
}
course_data = {
    "code":["CS 1301", "ACCT 2101", "MATH 1554", "MGT 3101"], 
    "names":["Intro to CS", "Into to Accounting", "Linear Algebra", "ORG BUSINESS"], 
    "semester_taken":["2nd", "3rd", "2nd", "2nd"],
    "skills":["I love Python, its so much fun !", "Money Money Moneyyy)", "Basically row reduction", "No idea whats going on..."],
    }
experience_data = {
    "Starbucks Barista": (["- I used to make and serve pretty coffee cups",
                                                                           "- Increased Company Revenue by 200,000 dollars", "- Made the Green Siren proud"], os.path.join(BASE_DIR, "Images", "cook.jpg")),

    "Beyonce vocal coach":(["- I taught Beyonce how to sing, and made who she is today!",
                                                            "- Also helped a few of my other friends like Tems, Rihanna and Ariana!"], os.path.join(BASE_DIR, "Images", "jelly.jpg")),
    "Mars Ambassador":(["- I am helping promote mars to the general population, we need more humans on mars!"], os.path.join(BASE_DIR, "Images", "cleaner.jpg"))

}

projects_data = {
    "Big Boss USA": "I managed to be the most influential, managing all the top corporations in the world! ",
    "How Well Do You Know Me? Quiz": "An interactive Streamlit quiz testing how well you really know me: covering my school, major, favorite color, and my best friend (don't get it wrong!).",
    
}

programming_data = {
    "Python": 90,
    "Java": 70,
    "C": 40,
}

#CHANGE BELOW (OPTIONAL)
programming_icons = {
    "Python": "🐍",
    "Java": "☕",
    "C": "🔍",
}
spoken_icons = {"French": "🇫🇷",
    "English": "🇬🇧",
    "Swahili":"🇨🇩"
}

#CHANGE BELOW
spoken_data = {
    "English": "Fluent",
    "French": "Beginner",
    "Swahili": "Fluent",
}
leadership_data = {
    "TOP 3 best Dancer and Performer": (["- Elected Best Student of the Century"], os.path.join(BASE_DIR, "Images", "puff.jpg")),

}
activity_data={
    "GA Tech Afro-Dance Team": ["- Promoting the expression of dance and culture!", 
            "- Beyonce helped choreograph"]
}
