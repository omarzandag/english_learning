"""Short reading passages with comprehension questions."""

PASSAGES: list[dict] = [
    {
        "title": "A Morning at the Market",
        "level": "A2",
        "content": (
            "Every Saturday, Nora walks to the market near her house. She goes early, because the bread is still warm "
            "and the streets are quiet. Her neighbor, Mr Bernard, sells tomatoes, apples, and flowers. He always keeps "
            "a small bag of apples for Nora's son.\n\n"
            "This Saturday the weather is cold, so Nora wears a blue coat. She buys bread, milk, and six apples. "
            "Then she stops at a table where a student is selling used books. Nora chooses a short book about a dog "
            "that travels by train. It costs four euros.\n\n"
            "On the way home she meets her friend Leila. They talk about a holiday by the sea. Leila has already bought "
            "her train ticket, but Nora is still comparing prices. They agree to have coffee next week and decide together."
        ),
        "questions": [
            {
                "id": 1,
                "question": "Why does Nora go to the market early?",
                "options": [
                    "The bread is still warm and the streets are quiet.",
                    "The market closes before breakfast.",
                    "She works at the book table.",
                    "Mr Bernard asks her to open the shop.",
                ],
                "correct_index": 0,
                "explanation": "The first paragraph says she goes early because the bread is still warm and the streets are quiet.",
            },
            {
                "id": 2,
                "question": "What does Nora buy from Mr Bernard's goods?",
                "options": ["Six apples", "A train ticket", "Flowers for Leila", "A blue coat"],
                "correct_index": 0,
                "explanation": "She buys bread, milk, and six apples. The apples are the item connected with Mr Bernard.",
            },
            {
                "id": 3,
                "question": "What have the two friends not finished deciding?",
                "options": [
                    "Nora's holiday travel plans",
                    "The price of the used book",
                    "The color of Nora's coat",
                    "Which fruit Mr Bernard will sell",
                ],
                "correct_index": 0,
                "explanation": "Leila already has a ticket, but Nora is still comparing prices and they will decide together next week.",
            },
        ],
    },
    {
        "title": "The Library Card",
        "level": "B1",
        "content": (
            "When Adam moved to the city, he did not know many people. His office was busy, and in the evening his small "
            "apartment felt quiet. One Thursday he walked into the public library to return a map he had found on a bus seat. "
            "The librarian, Ms Costa, thanked him and asked whether he had a library card.\n\n"
            "Adam said he did not. Ms Costa explained that a card was free for anyone who lived in the city. With it he could "
            "borrow books, use the computers, and join the Thursday conversation group. The group was for people who wanted "
            "to practice English. They talked for forty minutes about ordinary subjects: food, work, weather, and weekend plans.\n\n"
            "Adam joined the next meeting. He was nervous at first and spoke only twice. A woman named Hana suggested that "
            "new members prepare one short story each week. Adam chose a story about losing his keys on his first day at work. "
            "People laughed in a kind way, and he left with two books and a reason to come back."
        ),
        "questions": [
            {
                "id": 1,
                "question": "Why did Adam first go to the library?",
                "options": [
                    "To return a map he had found",
                    "To apply for a job",
                    "To meet Hana",
                    "To buy a conversation-group ticket",
                ],
                "correct_index": 0,
                "explanation": "He went in to return a map he had found on a bus seat.",
            },
            {
                "id": 2,
                "question": "What is true about the library card?",
                "options": [
                    "It is free for city residents.",
                    "It costs four euros a month.",
                    "It is only for English teachers.",
                    "It allows people to keep books permanently.",
                ],
                "correct_index": 0,
                "explanation": "Ms Costa says a card is free for anyone who lives in the city.",
            },
            {
                "id": 3,
                "question": "How did Adam feel at the start of the meeting?",
                "options": ["Nervous", "Angry", "Bored", "Confident"],
                "correct_index": 0,
                "explanation": "The passage says he was nervous at first and spoke only twice.",
            },
        ],
    },
    {
        "title": "A Rainy Train Journey",
        "level": "A2",
        "content": (
            "Lina's train to Lille was at half past seven in the morning. She arrived at the station early and bought a ticket "
            "from the machine. The sky was grey, and soon it started to rain. She waited under the roof with a cup of tea.\n\n"
            "On the train she sat by the window. A boy about ten years old sat with his father across from her. The boy read "
            "a book about planets, then asked Lina what time they would arrive. \"At ten o'clock,\" she said. He smiled and "
            "returned to the book.\n\n"
            "Near Arras the train stopped for fifteen minutes because of a problem on the line. Some passengers were unhappy, "
            "but the father used the time to explain a picture of Mars. The train moved again, and Lina reached Lille only "
            "twenty minutes late. She was wet from the walk to her hotel, but she was glad the journey was finished."
        ),
        "questions": [
            {
                "id": 1,
                "question": "What time was Lina's train?",
                "options": ["7:30 a.m.", "10:00 a.m.", "7:00 p.m.", "10:30 a.m."],
                "correct_index": 0,
                "explanation": "The train was at half past seven in the morning.",
            },
            {
                "id": 2,
                "question": "Why did the train stop near Arras?",
                "options": [
                    "There was a problem on the line.",
                    "The passengers wanted tea.",
                    "Lina lost her ticket.",
                    "The boy needed to buy a book.",
                ],
                "correct_index": 0,
                "explanation": "The train stopped for fifteen minutes because of a problem on the line.",
            },
            {
                "id": 3,
                "question": "How late was Lina when she reached Lille?",
                "options": ["Twenty minutes", "One hour", "Fifteen seconds", "She was early"],
                "correct_index": 0,
                "explanation": "She reached Lille only twenty minutes late.",
            },
        ],
    },
    {
        "title": "Choosing a Course",
        "level": "B2",
        "content": (
            "Before Maya enrolled in an evening course, she compared three options with unusual care. The first was a grammar "
            "class that met twice a week and followed a comprehensive textbook. The second was a conversation workshop limited "
            "to twelve students. The third was an online writing course that asked for one essay every Sunday.\n\n"
            "Maya's goal was practical. She had recently become responsible for writing short reports at work, and she knew "
            "that speaking in meetings was still difficult. A colleague suggested the conversation workshop, but Maya was "
            "reluctant to speak in front of strangers. She also estimated that travel to the grammar class would take forty "
            "minutes each way, which was hardly feasible after a long day.\n\n"
            "In the end she chose the writing course and made a separate plan for speaking. Every Friday she would meet a "
            "classmate in a café and talk for thirty minutes, using questions they prepared in advance. The decision was not "
            "perfect, but it was coherent: the course matched the reports she had to produce, and the café meetings gave her "
            "a small, regular chance to speak. After a month she noticed a significant improvement in the structure of her "
            "paragraphs, although she still paused too often when she gave an opinion."
        ),
        "questions": [
            {
                "id": 1,
                "question": "What kind of work pushed Maya to study?",
                "options": [
                    "Writing short reports and speaking in meetings",
                    "Teaching a grammar textbook",
                    "Managing a café on Fridays",
                    "Designing an online platform",
                ],
                "correct_index": 0,
                "explanation": "She writes short reports at work and still finds speaking in meetings difficult.",
            },
            {
                "id": 2,
                "question": "Why did she reject the grammar class?",
                "options": [
                    "The journey would take too long after work.",
                    "It did not offer a textbook.",
                    "It was limited to twelve students.",
                    "It required an essay every Sunday.",
                ],
                "correct_index": 0,
                "explanation": "Travel would take forty minutes each way, which she did not think was feasible after a long day.",
            },
            {
                "id": 3,
                "question": "What improved after a month?",
                "options": [
                    "The structure of her paragraphs",
                    "Her travel time to class",
                    "Her ability to speak with no pauses",
                    "The number of reports she had to write",
                ],
                "correct_index": 0,
                "explanation": "She noticed a significant improvement in paragraph structure, while she still paused when giving an opinion.",
            },
        ],
    },
    {
        "title": "The Community Garden",
        "level": "B1",
        "content": (
            "Behind the old school in Greendale there is a community garden. Ten years ago the ground was hard and full of "
            "stones. A small group of neighbors cleared it on weekends. They built wooden boxes, carried soil from a farm, "
            "and planted the first tomatoes.\n\n"
            "Today the garden has herbs, beans, flowers, and a corner for children. Anyone who lives nearby may take a few "
            "vegetables if they also help. Help can mean watering, repairing a box, or teaching a child the names of the plants. "
            "There is a notebook in a metal tin. People write what they take and what they do.\n\n"
            "Last spring a storm broke two boxes and flooded the path. The damage looked serious, but the neighbors repaired "
            "it within a week. Mrs Ellis, who has kept the notebook since the beginning, says the garden works because the "
            "rules are simple and the work is shared. She hopes the school will use it for science lessons next year."
        ),
        "questions": [
            {
                "id": 1,
                "question": "What was the land like ten years ago?",
                "options": [
                    "Hard and full of stones",
                    "Already full of wooden boxes",
                    "A science classroom",
                    "Flooded by a spring storm",
                ],
                "correct_index": 0,
                "explanation": "The opening says the ground was hard and full of stones.",
            },
            {
                "id": 2,
                "question": "What must people do if they take vegetables?",
                "options": [
                    "Help in some way",
                    "Pay Mrs Ellis",
                    "Live in the old school",
                    "Attend a science lesson",
                ],
                "correct_index": 0,
                "explanation": "Anyone nearby may take a few vegetables if they also help.",
            },
            {
                "id": 3,
                "question": "What does Mrs Ellis believe makes the garden work?",
                "options": [
                    "Simple rules and shared work",
                    "Money from the school",
                    "A new path built by the farm",
                    "Children writing the notebook alone",
                ],
                "correct_index": 0,
                "explanation": "She says it works because the rules are simple and the work is shared.",
            },
        ],
    },
]
