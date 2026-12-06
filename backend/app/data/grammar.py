"""Grammar lessons and multiple-choice questions used by the seed script."""

LESSONS: list[dict] = [
    {
        "title": "The present simple",
        "category": "tenses",
        "level": "A1",
        "sort_order": 1,
        "summary": "Use the present simple for habits, facts, and schedules.",
        "content": (
            "The present simple describes things that happen regularly, things that are always true, and timetables.\n\n"
            "For most verbs, the form is the base verb: I work, you work, we work, they work. "
            "With he, she, and it, add -s or -es: she works, he watches, it goes.\n\n"
            "Questions and negatives use do or does. Does she work here? They do not live in Paris. "
            "The main verb stays in the base form after do or does.\n\n"
            "Time expressions that often appear with this tense include every day, usually, always, on Mondays, and never."
        ),
        "examples": [
            {"sentence": "She walks to school every morning.", "note": "A repeated habit takes the present simple."},
            {"sentence": "Water boils at 100 degrees Celsius.", "note": "A general fact takes the present simple."},
            {"sentence": "Does the train leave at six?", "note": "Questions use do or does plus the base verb."},
        ],
    },
    {
        "title": "Past simple and present perfect",
        "category": "tenses",
        "level": "A2",
        "sort_order": 2,
        "summary": "The past simple fixes an event in finished time. The present perfect links the past to now.",
        "content": (
            "The past simple is for a completed action at a finished time. Signal words include yesterday, last week, in 2019, and ago. "
            "Regular verbs add -ed: visited, worked. Irregular verbs change form: go becomes went, see becomes saw.\n\n"
            "The present perfect is have or has plus the past participle: I have finished, she has lived. "
            "Use it for life experience without a finished time, for a situation that started in the past and continues, and for a recent event with a result now.\n\n"
            "Do not combine a finished time with the present perfect. Say I saw that film last night, not I have seen that film last night. "
            "Say I have lived here since 2019 when the situation is still true."
        ),
        "examples": [
            {"sentence": "We visited the museum last Saturday.", "note": "Last Saturday is finished time, so use the past simple."},
            {"sentence": "She has lived in this city since 2019.", "note": "Since plus a starting point uses the present perfect when she still lives there."},
            {"sentence": "I have lost my keys.", "note": "The result matters now: the keys are still missing, and no finished time is given."},
        ],
    },
    {
        "title": "Articles: a, an, and the",
        "category": "articles",
        "level": "A2",
        "sort_order": 3,
        "summary": "Choose a or an for one non-specific thing, and the when both people know which thing you mean.",
        "content": (
            "A and an introduce one countable thing that is not yet specific. Use a before a consonant sound and an before a vowel sound: a book, an apple, an hour, a university. "
            "The sound matters more than the spelling.\n\n"
            "The refers to something specific, something already mentioned, or something unique in the context: the sun, the teacher we met, the station.\n\n"
            "No article is used with most plural and uncountable nouns when you speak generally: I like music. Books are useful. "
            "Jobs after be take a or an: She is an engineer."
        ),
        "examples": [
            {"sentence": "I need an umbrella.", "note": "Umbrella starts with a vowel sound, so use an."},
            {"sentence": "The sun rises in the east.", "note": "There is one sun we all know, so use the."},
            {"sentence": "She is an engineer.", "note": "A singular job title takes a or an."},
        ],
    },
    {
        "title": "Prepositions of time and place",
        "category": "prepositions",
        "level": "A2",
        "sort_order": 4,
        "summary": "In, on, and at follow regular patterns for time and for place.",
        "content": (
            "For time, use at with clock times and a few fixed expressions: at 7:30, at noon, at night. "
            "Use on with days and dates: on Monday, on 3 May. Use in with months, years, seasons, and parts of the day: in June, in 2024, in the morning.\n\n"
            "For place, use at for a point: at the station, at the door. Use in for being inside a space: in the kitchen, in Paris. "
            "Use on for a surface: on the table, on the wall.\n\n"
            "Other common prepositions describe movement or position: through the park, between the banks, under the bridge, across the street."
        ),
        "examples": [
            {"sentence": "The meeting is on Monday.", "note": "Days take on."},
            {"sentence": "She arrived at the station at noon.", "note": "A station as a point takes at, and noon takes at."},
            {"sentence": "They walked through the park.", "note": "Through describes movement from one side to the other inside an area."},
        ],
    },
    {
        "title": "Zero and first conditionals",
        "category": "conditionals",
        "level": "B1",
        "sort_order": 5,
        "summary": "The zero conditional states a general truth. The first conditional talks about a real future possibility.",
        "content": (
            "The zero conditional is if plus the present simple, and the present simple in the result. "
            "It describes what always happens: If you heat ice, it melts.\n\n"
            "The first conditional is if plus the present simple, and will plus the base verb in the result. "
            "It describes a real possibility: If it rains tomorrow, we will stay inside. "
            "The if-clause does not take will.\n\n"
            "You can put the result first and drop the comma: We will stay inside if it rains tomorrow."
        ),
        "examples": [
            {"sentence": "If you heat ice, it melts.", "note": "A scientific result uses the zero conditional."},
            {"sentence": "If it rains tomorrow, we will stay inside.", "note": "A real future possibility uses will in the result."},
            {"sentence": "If you leave early, you will catch the bus.", "note": "The if-clause stays in the present simple."},
        ],
    },
    {
        "title": "Second and third conditionals",
        "category": "conditionals",
        "level": "B2",
        "sort_order": 6,
        "summary": "The second conditional imagines the present or future. The third conditional imagines a different past.",
        "content": (
            "The second conditional is if plus the past simple, and would plus the base verb. "
            "It describes an unreal or unlikely situation now or in the future: If I had more time, I would read more. "
            "With the verb be, were is the careful form for every person: If I were you, I would ask.\n\n"
            "The third conditional is if plus the past perfect, and would have plus the past participle. "
            "It imagines a past that did not happen: If she had studied, she would have passed.\n\n"
            "Do not mix the time of the two clauses unless you intentionally make a mixed conditional, which is a later topic."
        ),
        "examples": [
            {"sentence": "If I had more time, I would read more.", "note": "An unreal present uses the second conditional."},
            {"sentence": "If she had studied, she would have passed the exam.", "note": "An unreal past uses the third conditional."},
            {"sentence": "I would travel more if I had the money.", "note": "The result can come before the if-clause."},
        ],
    },
    {
        "title": "Modal verbs",
        "category": "modal verbs",
        "level": "B1",
        "sort_order": 7,
        "summary": "Modals add meanings such as ability, permission, advice, and obligation. They are followed by the base verb.",
        "content": (
            "Common modals are can, could, may, might, must, shall, should, will, and would. "
            "A modal is followed by the base verb, never by to, and it does not take -s: she can speak, not she cans speak or she can to speak.\n\n"
            "Can expresses ability and informal permission. May is more formal for permission. Must expresses a strong obligation or a logical conclusion. "
            "Should gives advice. Might and could express a weaker possibility.\n\n"
            "The negative is formed with not: you must not smoke here, you should not skip breakfast. "
            "Questions invert the modal and the subject: May I borrow your pen?"
        ),
        "examples": [
            {"sentence": "You must wear a seat belt.", "note": "Must plus the base verb expresses obligation."},
            {"sentence": "May I borrow your pen?", "note": "May asks for permission."},
            {"sentence": "She can speak three languages.", "note": "Can expresses ability and does not take -s."},
        ],
    },
    {
        "title": "The passive voice",
        "category": "passive voice",
        "level": "B1",
        "sort_order": 8,
        "summary": "The passive puts the receiver of the action first. Form it with be and the past participle.",
        "content": (
            "Use the passive when the action or the receiver matters more than the person who does it, or when the doer is unknown. "
            "The form is a tense of be plus the past participle: is spoken, was sent, are cleaned.\n\n"
            "The tense is carried by be. Present: English is spoken here. Past: The letter was sent yesterday. "
            "Present continuous: The road is being repaired. Present perfect: The work has been finished.\n\n"
            "If you name the doer, add a by-phrase: The letter was sent by the office. "
            "Only transitive verbs, verbs that take an object, can normally be passive."
        ),
        "examples": [
            {"sentence": "The letter was sent yesterday.", "note": "Past passive: was plus the past participle."},
            {"sentence": "English is spoken all over the world.", "note": "Present passive when the doer is people in general."},
            {"sentence": "The windows are cleaned every Friday.", "note": "A plural subject takes are."},
        ],
    },
    {
        "title": "Reported speech",
        "category": "reported speech",
        "level": "B2",
        "sort_order": 9,
        "summary": "When you report someone's words later, the tense, pronouns, and time words often move one step back.",
        "content": (
            "Direct speech quotes the words: She said, \"I am tired.\" Reported speech tells them: She said that she was tired.\n\n"
            "If the reporting verb is in the past, the tense usually shifts back. Present simple becomes past simple. "
            "Present perfect and past simple often become past perfect. Will becomes would. Can becomes could.\n\n"
            "Pronouns change to match the new speaker: I becomes she or he, we becomes they. "
            "Time words may change too: today can become that day, tomorrow can become the next day.\n\n"
            "That is often optional: She said she was tired. Questions use a statement word order: He asked where I lived."
        ),
        "examples": [
            {"sentence": "She said that she was tired.", "note": "Am becomes was after a past reporting verb."},
            {"sentence": "He said that he would call me.", "note": "Will becomes would."},
            {"sentence": "They said that they had finished the work.", "note": "A finished past action is often reported with the past perfect."},
        ],
    },
    {
        "title": "Ways of talking about the future",
        "category": "tenses",
        "level": "B1",
        "sort_order": 10,
        "summary": "Will, going to, and the present simple each point to the future in a different way.",
        "content": (
            "Use will plus the base verb for a decision made at the moment of speaking, for offers, and for predictions based on opinion: "
            "I forgot my book. I will lend you mine.\n\n"
            "Use be going to for a plan already made, and for a prediction with present evidence: "
            "Look at those clouds. It is going to rain. We are going to visit Lyon in June.\n\n"
            "Use the present simple for a timetable that someone else fixed: The train leaves at 18:40. "
            "The present continuous is for a personal arrangement: I am meeting Sam at four."
        ),
        "examples": [
            {"sentence": "Look at those clouds. It is going to rain.", "note": "Present evidence points to going to."},
            {"sentence": "The train leaves at 18:40.", "note": "A published timetable uses the present simple."},
            {"sentence": "Don't worry, I will lend you mine.", "note": "A decision made now uses will."},
        ],
    },
]

QUESTIONS: list[dict] = [
    {
        "lesson_title": "The present simple",
        "category": "tenses",
        "level": "A1",
        "prompt": "She ___ to school every day.",
        "options": ["goes", "go", "going", "gone"],
        "correct_index": 0,
        "explanation": "With she, the present simple verb takes -s or -es. The habit is every day, so the form is goes.",
    },
    {
        "lesson_title": "The present simple",
        "category": "tenses",
        "level": "A1",
        "prompt": "They ___ coffee in the morning.",
        "options": ["drink", "drinks", "drank", "drunk"],
        "correct_index": 0,
        "explanation": "They takes the base form in the present simple. Drank is past, and drunk is the past participle.",
    },
    {
        "lesson_title": "The present simple",
        "category": "tenses",
        "level": "A1",
        "prompt": "___ he live in Lyon?",
        "options": ["Does", "Do", "Is", "Has"],
        "correct_index": 0,
        "explanation": "A present simple question with he uses does. The main verb live stays in the base form.",
    },
    {
        "lesson_title": "Past simple and present perfect",
        "category": "tenses",
        "level": "A2",
        "prompt": "I ___ my keys yesterday.",
        "options": ["lost", "have lost", "lose", "am losing"],
        "correct_index": 0,
        "explanation": "Yesterday is finished time, so the past simple lost is required.",
    },
    {
        "lesson_title": "Past simple and present perfect",
        "category": "tenses",
        "level": "B1",
        "prompt": "She ___ in this city since 2019.",
        "options": ["has lived", "lived", "lives", "is live"],
        "correct_index": 0,
        "explanation": "Since 2019 marks a start that continues to now, so the present perfect has lived is the right form.",
    },
    {
        "lesson_title": "Past simple and present perfect",
        "category": "tenses",
        "level": "A2",
        "prompt": "We ___ the museum last Saturday.",
        "options": ["visited", "have visited", "visit", "visiting"],
        "correct_index": 0,
        "explanation": "Last Saturday is a finished time, so use the past simple visited.",
    },
    {
        "lesson_title": "Articles: a, an, and the",
        "category": "articles",
        "level": "A2",
        "prompt": "I need ___ umbrella.",
        "options": ["an", "a", "the", "some"],
        "correct_index": 0,
        "explanation": "Umbrella begins with a vowel sound, and the umbrella is not a specific one yet, so use an.",
    },
    {
        "lesson_title": "Articles: a, an, and the",
        "category": "articles",
        "level": "A2",
        "prompt": "___ sun rises in the east.",
        "options": ["The", "A", "An", "Some"],
        "correct_index": 0,
        "explanation": "There is one sun in this context, so the specific article the is used.",
    },
    {
        "lesson_title": "Articles: a, an, and the",
        "category": "articles",
        "level": "A2",
        "prompt": "She is ___ engineer.",
        "options": ["an", "a", "the", "one"],
        "correct_index": 0,
        "explanation": "Engineer starts with a vowel sound. A singular job after be takes an here.",
    },
    {
        "lesson_title": "Prepositions of time and place",
        "category": "prepositions",
        "level": "A2",
        "prompt": "The meeting is ___ Monday.",
        "options": ["on", "in", "at", "by"],
        "correct_index": 0,
        "explanation": "Days of the week take on.",
    },
    {
        "lesson_title": "Prepositions of time and place",
        "category": "prepositions",
        "level": "A2",
        "prompt": "She arrived ___ the station at noon.",
        "options": ["at", "in", "on", "into"],
        "correct_index": 0,
        "explanation": "Arrive at is used for a point such as a station. Arrive in is used for a city or country.",
    },
    {
        "lesson_title": "Prepositions of time and place",
        "category": "prepositions",
        "level": "A2",
        "prompt": "We walked ___ the park and came out on the other side.",
        "options": ["through", "during", "since", "against"],
        "correct_index": 0,
        "explanation": "Through describes movement inside an area from one side toward the other.",
    },
    {
        "lesson_title": "Zero and first conditionals",
        "category": "conditionals",
        "level": "B1",
        "prompt": "If you heat ice, it ___.",
        "options": ["melts", "melted", "would melt", "will melted"],
        "correct_index": 0,
        "explanation": "This is a general truth, so both clauses use the present simple.",
    },
    {
        "lesson_title": "Zero and first conditionals",
        "category": "conditionals",
        "level": "B1",
        "prompt": "If it rains tomorrow, we ___ inside.",
        "options": ["will stay", "stayed", "would stay", "staying"],
        "correct_index": 0,
        "explanation": "A real future possibility uses the first conditional: if plus present, will plus base verb.",
    },
    {
        "lesson_title": "Zero and first conditionals",
        "category": "conditionals",
        "level": "B1",
        "prompt": "If you ___ early, you will catch the bus.",
        "options": ["leave", "left", "would leave", "leaving"],
        "correct_index": 0,
        "explanation": "In the first conditional the if-clause uses the present simple, not will or the past.",
    },
    {
        "lesson_title": "Second and third conditionals",
        "category": "conditionals",
        "level": "B2",
        "prompt": "If I ___ more time, I would read more.",
        "options": ["had", "have", "would have", "has"],
        "correct_index": 0,
        "explanation": "The second conditional uses the past simple in the if-clause and would in the result.",
    },
    {
        "lesson_title": "Second and third conditionals",
        "category": "conditionals",
        "level": "B2",
        "prompt": "If she had studied, she ___ the exam.",
        "options": ["would have passed", "will pass", "passed", "would pass"],
        "correct_index": 0,
        "explanation": "The third conditional imagines a different past: would have plus the past participle.",
    },
    {
        "lesson_title": "Second and third conditionals",
        "category": "conditionals",
        "level": "B2",
        "prompt": "I would travel more if I ___ the money.",
        "options": ["had", "have", "had had", "would have"],
        "correct_index": 0,
        "explanation": "This is an unreal present, so the if-clause uses the past simple had.",
    },
    {
        "lesson_title": "Modal verbs",
        "category": "modal verbs",
        "level": "B1",
        "prompt": "You ___ wear a seat belt in the car.",
        "options": ["must", "must to", "should to", "can to"],
        "correct_index": 0,
        "explanation": "A modal is followed directly by the base verb. Do not add to.",
    },
    {
        "lesson_title": "Modal verbs",
        "category": "modal verbs",
        "level": "A2",
        "prompt": "___ I borrow your pen?",
        "options": ["May", "Must to", "Shoulds", "Do can"],
        "correct_index": 0,
        "explanation": "May I is a polite request for permission. Modals do not take -s and are not followed by to.",
    },
    {
        "lesson_title": "Modal verbs",
        "category": "modal verbs",
        "level": "A2",
        "prompt": "She ___ speak three languages.",
        "options": ["can", "cans", "can to", "musts"],
        "correct_index": 0,
        "explanation": "Can expresses ability. It never takes -s, even with she.",
    },
    {
        "lesson_title": "The passive voice",
        "category": "passive voice",
        "level": "B1",
        "prompt": "The letter ___ yesterday.",
        "options": ["was sent", "sent", "is send", "were send"],
        "correct_index": 0,
        "explanation": "A singular subject in the past passive uses was plus the past participle sent.",
    },
    {
        "lesson_title": "The passive voice",
        "category": "passive voice",
        "level": "B1",
        "prompt": "English ___ all over the world.",
        "options": ["is spoken", "speaks", "was speak", "speaking"],
        "correct_index": 0,
        "explanation": "The present passive is is plus the past participle when the doer is not important.",
    },
    {
        "lesson_title": "The passive voice",
        "category": "passive voice",
        "level": "B1",
        "prompt": "The windows ___ every Friday.",
        "options": ["are cleaned", "is cleaned", "clean", "was clean"],
        "correct_index": 0,
        "explanation": "Windows is plural, so the present passive uses are plus the past participle.",
    },
    {
        "lesson_title": "Reported speech",
        "category": "reported speech",
        "level": "B2",
        "prompt": 'She said, "I am tired." Later you report: She said that she ___ tired.',
        "options": ["was", "is", "were being", "be"],
        "correct_index": 0,
        "explanation": "After said, the present am usually shifts back to was. The pronoun changes from I to she.",
    },
    {
        "lesson_title": "Reported speech",
        "category": "reported speech",
        "level": "B2",
        "prompt": 'He said, "I will call you." You report: He said that he ___ me.',
        "options": ["would call", "will call", "calls", "called to"],
        "correct_index": 0,
        "explanation": "Will shifts to would in reported speech after a past reporting verb. You becomes me.",
    },
    {
        "lesson_title": "Reported speech",
        "category": "reported speech",
        "level": "B2",
        "prompt": 'They said, "We finished the work." You report: They said that they ___ the work.',
        "options": ["had finished", "have finished", "finish", "finishing"],
        "correct_index": 0,
        "explanation": "A past simple action is often reported with the past perfect after said.",
    },
    {
        "lesson_title": "Ways of talking about the future",
        "category": "tenses",
        "level": "B1",
        "prompt": "Look at those dark clouds. It ___ rain.",
        "options": ["is going to", "will to", "goes to", "is go to"],
        "correct_index": 0,
        "explanation": "The clouds are present evidence, so be going to is the natural choice. Will is not followed by to.",
    },
    {
        "lesson_title": "Ways of talking about the future",
        "category": "tenses",
        "level": "B1",
        "prompt": "According to the timetable, the train ___ at 18:40.",
        "options": ["leaves", "is going leave", "left", "leave"],
        "correct_index": 0,
        "explanation": "A fixed public timetable uses the present simple.",
    },
    {
        "lesson_title": "Ways of talking about the future",
        "category": "tenses",
        "level": "B1",
        "prompt": "I forgot my book. Don't worry, I ___ you mine.",
        "options": ["will lend", "lend", "am lend", "going lend"],
        "correct_index": 0,
        "explanation": "The decision is made at the moment of speaking, so will plus the base verb is used.",
    },
]
