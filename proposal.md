# Proposal

## What will (likely) be the title of your project?

PawCheck: Cat Food Checker and Calorie Calculator

## In just a sentence or two, summarize your project. (E.g., "A website that lets you buy and sell stocks.")

PawCheck is a Python desktop application that helps cat owners understand the nutritional information of cat food and estimate their cats' daily calorie requirements. Users can search for cat food products, check their ingredients, compare nutritional values, and calculate their cats' estimated daily calorie needs.

## In a paragraph or more, detail your project. What will your software do? What features will it have? How will it be executed?

PawCheck will be a desktop application developed using Python and Tkinter. The application will provide several tools to help cat owners make more informed decisions about their cats' food and nutrition.

The first feature will be a Cat Food Checker, which allows users to search for a cat food product from a dataset. The application will display important nutritional information, including ingredients, calories, protein, and fat. It will also check the ingredient list for potentially harmful ingredients, such as onions and garlic, and display a warning if any are detected.

The second feature will be a Cat Calorie Calculator. Users will be able to enter their cat's name, breed, age, weight, and activity level. Based on the information provided, the program will calculate the cat's Resting Energy Requirement (RER) and estimate its daily calorie needs.

The third feature will be a Food Comparison tool that allows users to select two cat food products and compare their nutritional information side by side. This will help users identify differences in calories, protein, fat, and ingredients.

Lastly, the application will include a Cat Profile feature that allows users to save their cat's information and retrieve or update it later. This will make it easier for users to access their cat's information without having to enter it every time they use the application.

I plan to use Python and Tkinter to create the graphical user interface, Pandas to read and organize the cat food dataset, and CSV files to store cat food products and cat profiles. The application will run locally on a computer, and users will interact with it through buttons, text fields, dropdown menus, and other GUI components.


## If planning to combine 1051's final project with another course's final project, with which other course? And which aspect(s) of your proposed project would relate to 1051, and which aspect(s) would relate to the other course?

Not applicable. This project will be completed independently for CIS 1051.

## If planning to collaborate with 1 or 2 classmates for the final project, list their names, email addresses, and the names of their assigned TAs below.

Not applicable. I plan to work individually.


## In the world of software, most everything takes longer to implement than you expect. And so it's not uncommon to accomplish less in a fixed amount of time than you hope.

### In a sentence (or list of features), define a GOOD outcome for your final project. I.e., what WILL you accomplish no matter what?

I will create a functional desktop application that allows users to search for cat food products, view their nutritional information, and calculate their cat's estimated daily calorie requirements using information entered by the user.

### In a sentence (or list of features), define a BETTER outcome for your final project. I.e., what do you THINK you can accomplish before the final project's deadline?

In addition to the basic features, I plan to implement the ingredient warning system, food comparison tool, and the ability to save and retrieve cat profiles using CSV files.

### In a sentence (or list of features), define a BEST outcome for your final project. I.e., what do you HOPE to accomplish before the final project's deadline?

I hope to complete all proposed features and create a polished, user-friendly graphical interface. I would also like to include additional functionality, such as filtering cat food products by nutritional information, allowing users to edit or delete saved cat profiles, and displaying recommendations based on the cat's estimated calorie needs.

## In a paragraph or more, outline your next steps. What new skills will you need to acquire? What topics will you need to research? If working with one of two classmates, who will do what?

My first step will be to research cat nutritional requirements and identify the information needed for the calorie calculator. I will need to understand how to calculate the Resting Energy Requirement (RER) and how activity levels affect a cat's estimated daily calorie needs. I will also research common ingredients that may be harmful to cats so I can develop an ingredient warning system.

Next, I will create a small dataset of cat food products by researching their nutritional labels and ingredient lists. I will organize this information into a CSV file that can be read and processed using Pandas. After preparing the dataset, I will begin developing the individual features, starting with the cat food search function and calorie calculator.

I will also need to learn more about Tkinter, particularly how to create multiple application windows or frames, connect buttons to functions, and retrieve information from user input fields. Additionally, I will practice reading and writing CSV files so users can save and retrieve their cat profiles.

Once the individual features are working, I will integrate them into one application, test the program with different inputs, and fix any errors. Finally, I will improve the graphical interface and make sure the application is easy to navigate and understand.

Since I will be working individually, I will be responsible for researching, designing, programming, testing, and completing all parts of the project.

RER=70×("weight in kg" )^0.75
