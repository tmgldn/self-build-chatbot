# COMP3074 Coursework: An Interactive NLP-based AI System

Deadline: 3pm, 10th Dec

IMPORTANT!!!

- **DON'T be offensive anywhere with code/language**
- **DON'T submit something that doesn't run/open/use an irregular format**

# Deliverable 1. Interactive NLP-based AI system (30%)

- Any part of assessment performed by lib not counted towards grade.
- use Python, standard lib, numpy, scipy, scikit-learn (and dependencies), nltk except for nltk.chat
- cite anything I copy paste
- only use NLP taught in lectures/labs

- Chatbot in Python
  - Core NLP architecture
    - (60-70) Good writing with a few mistakes or typos, or structural issues. There might be misuse
      of jargon or citations.
    - (70-80) Excellent writing, few, or no typos/mistakes. Well-presented and structured paper,
      using scientific jargon correctly, using citations correctly.
    - (80+) Writing quality is comparable to a peer-reviewed research paper. Figures look
      professional. There are no or close to no errors/typos. The jargon used is professional and
      carefully selected.
  - Conversational design
    - (60-70) Conversational principles have all been implemented well, but could be improved by
      being done in more depth (e.g., covering edge cases better) and/or breadth (covering all
      principles equally well).
    - (70-80) Conversational principles have all been implemented very well, in both depth (they are
      implemented with more than a toy example) and breadth (all of them are implemented).
    - (80+) Conversational principles have all been implemented very well, and some in a creative or
      comprehensive way.

- include architectural features about processing text in lectures and labs
- follow conversational design principles as covered in lectures for good chatbot UX
- main functionality is to support user to make a transaction, e.g.:
  - Calendar management
  - Playlist management
  - My idea (help a user split a merged pdf into individual files)

- **EXPECTED FEATURES**
  - **Intent matching**
    - taking in user input and predicting user intent
      - can add some extra functions
        - user's name, storing, showing, editing, resetting
        - outputting current date and time
        - starting transaction dialogue
    - can go from simple text matching to similarity-based and ML-based approaches
  - **Identity management**
    - use in addressing them or when answering what their name is
    - can extend with other similar things
  - **Transactions**
    - use NLG techniques for bot output
    - use light NLP techniques for reading user input
    - > | Turn | Author | Text                                                                                                                                                                            |
      > | ---- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
      > | 1    | Bot    | Hello, welcome to the Skynet Travel Agency, how may I help?                                                                                                                     |
      > | 2    | User   | I would like to book a flight from London to Paris                                                                                                                              |
      > | 3    | Bot    | Would that be a return trip or a single flight?                                                                                                                                 |
      > | 4    | User   | A return trip please                                                                                                                                                            |
      > | 5    | Bot    | When were you thinking of going?                                                                                                                                                |
      > | 6    | User   | From the 10th to the 19th?                                                                                                                                                      |
      > | 7    | Bot    | I’m sorry, I am going to need more details than that – please use the precise dates of your trip and whether you are flexible in your dates                                     |
      > | 8    | User   | 10/11/2021 to 19/11/2021, and I am flexible                                                                                                                                     |
      > | 9    | Bot    | Thank you, I will search my database for available tickets. Please wait.                                                                                                        |
      > | 10   | Bot    | I have one flight available on the 10th from London to Paris, but no flight from Paris to London on the 19th, would you like to change the return date or book a single flight? |
      > | 11   | User   | Change the date to the 20th                                                                                                                                                     |
  - **Information retrieval**
    - NLP read then perform basically a search
    - interprets query from user and returns one or more relevant results (i.e. entries from db)
    - expects indexing system
    - presumably perf is important here
  - **Question answering**
    - Version of info retrieval that returns just answer for given question
  - **Small talk**
    - can have short discussions about shallow topics:
      - e.g. “hello”, “how are you”, “how’s the weather”, etc.
    - no need for long convos, either single turn or multi-turn (i.e. follow-ups)
- **EXPECTED EXECUTION**
  - **Prompt design**
    - conversational markers/key phrases used?
    - are prompts clear, concise, structured to support the user/task?
  - **Discoverability**
    - contextual help provided
      - e.g. if a user asks for help at any point, they get help
      - maybe support a query to ask for general help
      - and finally a query to ask about functionality/content/scope
  - **Error handling**
    - should have solid error handling strats
  - **Personalisation**
    - maybe add option to change colours of output?
    - and obvs use their name
  - **Confirmation**
    - use a confirmation strategy somewhere
  - **Context**
    - Perhaps using gender pronouns might be a nice way of achieving this?

Marking criteria

- **Core architecture / features** (50%)
  - a\. Structure and commenting
  - b\. Effect of bugs
  - c\. Presence of non-referenced code
  - d\. Quality of implementation
- **Conversational design** (50%)
  - a\. Quality of design principles implementation
  - b\. Conversational user experience

# Deliverable 2. Report (60%)

PDF Report (2.7-3k words incl tables/figures, excl citations)

- cite sources where appropriate
- Report
  - Description of the architecture and conversational design
    - (60-70) Both architecture and conv. design are well described, but there may be some
      improvement of the description of functionality, implementation, or justification. The
      features which are implemented are sensible and well justified, and the justifications are
      grounded in an adequate understanding of the context of the conversational AI that is being
      built.
    - (70-80) Both architecture and conv. design are very well described, and no improvement are
      needed of the description of functionality, implementation, and justification. Everything is
      reasonably justified and contextualised. Everything is described with sufficient depth.
    - (80+) Very effective description of the functionality, implementation, and justification of
      the architecture and conversational design, written to the standard of an academic paper.
  - Evaluation
    - (60-70) Both usability and performance testing are good, but there but there is room for some
      improvement. Appropriate figures are used to visualise the results if necessary. Results are
      commented on in an adequate manner, without exaggeration or excessive extrapolation.
    - (70-80) Both usability and performance testing are very good. They could be improved with some
      additional polish: more depth (more detailed experiments, more detailed analysis) or more
      breadth (larger experiments). The results are properly discussed and contextualised to the
      problem that is being solved.
    - (80+) Both usability and performance testing have been done to near-publishable standard.
  - Discussion
    - (60-70) Detailed discussion (from a practical and ethics perspective) of results of the
      evaluation but has some room for improvements. The discussion goes into sufficient depth and
      is contextualised with respect to the problem being solved.
    - (70-80) In-depth discussion (from a practical and ethics perspective) of results of the
      evaluation - there is no significant need for improvement.
    - (80+) In-depth discussion of results of the evaluation and the application area and is of
      near-publishable quality.
- use single column ACM template for LaTeX. Effort expected in presentation.
- structure:
  - **Introduction** – introduce your system briefly.
  - (approximately 2/3 of the overall word count)
    - **Chatbot Architecture** – technical description of system.
      - (a) **functionality** (what it does)
      - (b) **implementation**: how you built it
      - (c) **justification**: why you built it that way.
      - Necessary images, flowcharts, and general illustrations welcome (see https://drawio.com).
      - Reference relevant snippets of code in report (or by project file path if large).
    - **Conversational Design**
      - describe how you implemented the Conversational Principles.
  - **Evaluation**
    - how you evaluated your project, i.e., usability, testing and performance testing.
  - **Discussion** – Reflect on the results of evaluation (and perhaps general usefulness).
- ensure each of these are thoroughly covered (as they are assessment criteria)
  - **Description of the system**
    - Software architecture
    - Conversational design
  - **Evaluation**
    - User evaluation
    - Performance
  - **Discussion**
    - Reflection on your results using Responsible Research and Innovation (RRI)
    - Reflection on your application area using RRI
  - **Writing quality**
    - Sensible structure and presentation
    - Writing clarity
    - Grammar and typos
    - Sensible use of diagrams and screenshots

## Deliverable 3. Demonstration video (10%)

Provided as mp4 with safe codec.

- Narrated in 4.5-5mins to demo system in use (screen cap)
- Demo:
  - different features you implemented
  - conversational design principles you followed
  - DO NOT show the code, show it from user POV
  - Use the time efficiently, avoid rushing
- Demo video
  - (60-70) The video is clear and well-structured and provides a good overview of the system and
    the implemented design principles.
  - (70-80) The video is very well done, provides a very good overview of the system and how it
    effectively implements the design principles.
  - (80+) The video is very creative, provides a comprehensive overview of the system and how it
    excels at the design principles
