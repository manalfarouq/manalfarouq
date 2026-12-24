<picture><source media="(max-width: 1011px)" srcset="assets/city-phone.svg"><img src="assets/city.svg" width="846" alt="Pixel art: Manal Farouqi types at a desk on a roof, at night, in front of a city. AI and data developer, Agadir."></picture>

<sub>This city is my last twelve months on GitHub. A building is a month, a window is a day, and the light is on when I contributed. It is redrawn every Monday by [a small Python script](city/city.py).</sub>

Hi, I'm Manal. I train models, put them behind an API, then look for what is wrong with them. By day I am an intern at Quanta International, and I am doing a Master's in data analysis and AI at Ibn Zohr University.

### Four files worth opening

A list of repositories says little, so here is where I would start reading.

**[`train_cnn.ipynb`](https://github.com/manalfarouq/Detection-d-Emotions-Faciales-/blob/main/notebooks/train_cnn.ipynb)**, a score that was too good<br>
This notebook says 93% on facial emotions. It is wrong: 82% of the validation images were also in the training set. On images it had never seen, the model gets 65.4%. The next step is to train it again without the duplicates.

**[`train_model1.ipynb`](https://github.com/manalfarouq/f1-live-ai-commentator/blob/main/notebooks/train_model1.ipynb)**, predicting a race without seeing the future<br>
The model learns from Formula 1 seasons up to 2019 and is tested from 2022 on. For drivers who finish, it is 1.31 places off on average.

**[`vision_service.py`](https://github.com/manalfarouq/f1-live-ai-commentator/blob/main/backend/app/services/vision_service.py)**, reading a TV screen<br>
The text reader only looks at the left 28% of the image, where the leaderboard is. Less image, less noise to misread.

**[`decisions.py`](https://github.com/manalfarouq/llm-service-orchestration/blob/main/services/catalog/decisions.py)**, a language model that cannot decide alone<br>
A person approves or refuses, and the same request sent twice is recorded once. This is my part of a team project with Doha Mounazil, who led it, and Zakaria Maghouri.

### Also here

[HR Pulse](https://github.com/manalfarouq/hr-pulse-ai) finds skills in job ads, [ZoroXP](https://github.com/manalfarouq/Sentiment-analysis-frontend) does sentiment analysis in a Windows XP window, and [RAG IT Assistant](https://github.com/manalfarouq/RAG-IT-Assistant) answers IT questions from a handbook.

Mostly written in Python, with FastAPI, TensorFlow, LightGBM, OpenCV, PostgreSQL and Docker. TypeScript and React when it needs a face.

### Say hello

The rest of the story is on [manalfarouqi.com](https://manalfarouqi.com/en/). You can also find me on [LinkedIn](https://www.linkedin.com/in/manal-farouqi/) or by [email](mailto:farouqimanal@gmail.com).
