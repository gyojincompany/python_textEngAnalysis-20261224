from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

engText = """
Modern cities thrive when technology, nature, and community grow together in balance.
Clean energy grids power homes, transit, and studios without choking neighborhood air.
Urban forests cool sidewalks, absorb rainfall, and give birds safe corridors to travel.
Public libraries serve as quiet laboratories where neighbors borrow books, tools, and ideas.
Bike lanes connect markets, schools, and clinics so daily errands feel effortless.
Open data helps researchers spot traffic bottlenecks, flooding risks, and energy waste early.
Local bakers, farmers, and artisans keep neighborhoods lively through weekly outdoor markets.
 thoughtful architecture invites sunlight into classrooms, workshops, and shared courtyards.
Community gardens turn empty lots into classrooms where children learn soil and seasons.
Smart sensors monitor water pressure, bridge vibration, and air quality in real time.
Accessible buses and trains widen opportunity for students, elders, and shift workers.
Designers test prototypes rapidly, learning from mistakes before scaling new civic services.
Museums host evening talks that turn complex science and history into shared stories.
Repair cafes teach residents to mend lamps, zippers, and laptops instead of discarding them.
Shared studios lower the barrier for musicians, coders, painters, and writers to collaborate.
Riverfront trails link parks together, encouraging runners, walkers, and families outdoors.
Resilient neighborhoods prepare for storms with microgrids, shade trees, and clear alerts.
Clear zoning encourages mixed housing near stations, reducing long commutes and congestion.
Mentorship programs pair experienced engineers with curious apprentices across every district.
When citizens participate in budgets and planning, cities become fairer, greener, and stronger.
"""

stop_words = set(STOPWORDS)

# 워드클라우드에 불용어에 필요하지 않은 단어 추가
stop_words.add("shared")

wc = WordCloud(font_path="C:/Windows/Fonts/malgun.ttf",
    stopwords=stop_words, width=800, height=600, background_color="white", colormap="viridis")
wc.generate(engText) # 빈도수를 자동으로 계산하여 빈도수 기반으로 워드클라우드 생성

plt.imshow(wc)
plt.axis("off")
plt.show()