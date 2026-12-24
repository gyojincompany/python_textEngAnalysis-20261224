import pandas as pd
import glob # 파일 처리 작업을 위한 모듈
import re # 정규식 표현 라이브러리

from functools import reduce # 2차원 리스트를 1차원 리스트로 줄이기 위한 모듈
from nltk.tokenize import word_tokenize
# 자연어처리 패키지(nltk.tokenize) 중에서 단어 토큰화 작업을 위한 모듈
from nltk.corpus import stopwords
# 자연어처리 패키지(nltk.corpus) 중에서 불용어 정보를 제공하는 모듈
from nltk.stem import WordNetLemmatizer
# 자연어처리 패키지(nltk.stem) 중에서 단어 형태의 일반화를 위해 표제어 추출하는 모듈

from collections import Counter # 데이터 집합에서 개수를 자동으로 계산해주는 모듈
from matplotlib import pyplot as plt
from wordcloud import WordCloud, STOPWORDS
# 워드 클라우드를 그리기 위해 사용할 워드클라우드용 불용어 모듈과 워드클라우드 모듈
import nltk



all_files_name = glob.glob("data/exportExcelData_*.xls")
# data 폴더 내의 10개 엑셀 파일의 파일이름을 모두 불러와서 list으로 저장
print(all_files_name)

all_files_data = []

for file_name in all_files_name:
    df = pd.read_excel(file_name)
    all_files_data.append(df)

# all_files_data->모든 엑셀파일이 저장
print(all_files_data[0])

# 10개의 엑셀 파일을 1개의 파일로 병합
all_files_data_concat = pd.concat(all_files_data, axis=0, ignore_index=True)
# 비어있는 첫번째 열 삭제
all_files_data_concat = all_files_data_concat.drop(all_files_data_concat.columns[0],axis=1)
print(all_files_data_concat)
print(all_files_data_concat.info())

# 논문들의 제목만 추출
all_title = all_files_data_concat["제목"]
print(all_title)

# nltk.download('stopwords')

# 제목을 분석 처리해줄 라이브러리 준비
# 영어 불용어 묶음 준비
stop_words = set(stopwords.words('english'))

# 표제어 추출을 위한 객체 준비
lemma = WordNetLemmatizer()

# nltk.download('punkt')
# nltk.download('wordnet')

words= []

for title in all_title:
    # 영문자를 제외한 모든 문자를 제거->공백문자로 변환
    enWords = re.sub(r"[^a-zA-Z]+"," ",str(title))
    # 영문자를 모두 소문자로 변경 후 토큰으로 만들기
    enWordsToken = word_tokenize(enWords.lower())
    # 불용어 제거
    enWordsTokenStop = [word for word in enWordsToken if word not in stop_words]
    # 표제어만 추출
    enWordsTokenStopLemma = [lemma.lemmatize(word) for word in enWordsTokenStop]

    words.append(enWordsTokenStopLemma)

print(words)
print("----------------전처리 끝--------------------")

# 2차원 리스트를 1차원 리스트로 차원 감소 reduce
words2 = list(reduce(lambda x,y:x+y,words))
print(words2)

# 각 단어들의 빈도수 분석->내리참순의 딕셔너리로 반환
count = Counter(words2)
# print(count)

word_count = dict()

# 빈도수 상위 50위 빈도수 단어만 추출
for tag, counts in count.most_common(50): # 상위 50위 빈도수만 추출
    # tag:단어이름, counts:빈도수
    if len(tag) > 1: # 단어의 길이가 1보다 큰 단어만 추출
        word_count[tag] = counts

# 단어의 길이가 2자 이상이고, 빈도수가 상위 50위 이상인 단어들의 딕셔너리 자료
print(word_count)

# ai 단어를 제거
del word_count["ai"]

sorted_keys = sorted(word_count, reverse = True, key=word_count.get)
# 빈도수의 내림차순 정렬된 단어의 이름들
print(sorted_keys)
sorted_values = sorted(word_count.values(), reverse=True)
# 빈도수의 내림차순으로 정렬한 빈도수 값들
print(sorted_values)

plt.bar(range(len(word_count)), sorted_values, align='center')
plt.xticks(range(len(word_count)), list(sorted_keys), rotation=75)
plt.show()

# 워드 클라우드 만들기
stop_words2 = set(STOPWORDS) # 워드클라우드 라이브러리에서 제공하는 불용어


wc = WordCloud(stopwords=stop_words2, width=1200, height=1200, background_color="ivory")
cloud = wc.generate_from_frequencies(word_count) # 빈도수 기반의 워드클라우드 만들기

plt.imshow(cloud)
plt.axis("off") # 워드클라우드 이미지에 출력되는 축 제거
plt.show()

cloud.to_file("data/ai_cloud.png") # 워드클라우드 이미지를 png 파일로 저장




