import streamlit as st

st.set_page_config(page_title="중2 영어 평가 문제지", page_icon="📝", layout="centered")

# --- 학교 시험지 스타일 CSS ---
st.markdown(
    r"""
    <style>
    st.markdown(
    r"""
    <style>
    .exam-sheet {
        border: 2px solid #4a5568;
        padding: 18px 22px;
        margin-bottom: 18px;
        border-radius: 6px;
        background-color: #1a202c;
        color: #f7fafc;
    }
    .exam-header-top {
        display: flex;
        justify-content: space-between;
        border-bottom: 2px solid #4a5568;
        padding-bottom: 8px;
        margin-bottom: 10px;
        font-weight: 700;
        font-size: 0.95rem;
        color: #e2e8f0;
    }
    .exam-title {
        text-align: center;
        font-size: 1.45rem;
        font-weight: 800;
        margin: 6px 0 12px 0;
        letter-spacing: 1px;
        color: #ffffff;
    }
    .exam-meta-box {
        display: flex;
        justify-content: space-between;
        border-top: 1px solid #4a5568;
        border-bottom: 1px solid #4a5568;
        padding: 6px 4px;
        font-size: 0.88rem;
        color: #cbd5e0;
    }
    .q-header {
        font-weight: 700;
        color: #63b3ed;
        margin-bottom: 6px;
        font-size: 0.95rem;
    }
    .q-passage {
        border-left: 4px solid #63b3ed;
        background-color: #1e293b;
        color: #f8fafc !important;
        padding: 12px 14px;
        margin: 8px 0 12px 0;
        font-size: 1rem;
        line-height: 1.65;
        border-radius: 4px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

    </style>
    """,
    unsafe_allow_html=True,
)

# 시험지 상단 헤더
st.markdown(
    r"""
    <div class="exam-sheet">
        <div class="exam-header-top">
            <span>제 2 학기 영어 평가</span>
            <span>중학교 2학년 (동아 · 윤정미)</span>
        </div>
        <div class="exam-title">영 어 문 제 지</div>
        <div class="exam-meta-box">
            <span><b>범위:</b> 2·5·7과, 6과 문법(지각동사·so~that), used to / there used to be</span>
            <span><b>문항:</b> 25문항 (선택형 23 · 논술형 2)</span>
            <span><b>만점:</b> 100점</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

circled = {1: "①", 2: "②", 3: "③", 4: "④"}

questions = [
    # --- 선택형 1~23 (각 4점) ---
    {
        "q_type": "선택형",
        "num": 1,
        "points": 4,
        "area": "2과 · to부정사(목적)",
        "stem": "다음 빈칸에 들어갈 말로 가장 알맞은 것은?",
        "box": r"I got up early __________ the first train to Busan.",
        "choices": [
            "① catch",
            "② to catch",
            "③ catching",
            "④ caught",
        ],
        "answer": 2,
        "explanation": "첫차를 타기 '위해서'라는 목적을 나타내므로 to + 동사원형(to catch)이 알맞아.",
    },
    {
        "q_type": "선택형",
        "num": 2,
        "points": 4,
        "area": "2과 · don't have to",
        "stem": "다음 중 밑줄 친 표현의 쓰임이 옳은 것은?",
        "box": "",
        "choices": [
            "① You don't have to bring your lunch tomorrow.",
            "② Tom don't have to wash the dishes today.",
            "③ We not have to wear uniforms on Fridays.",
            "④ She doesn't has to go to the clinic now.",
        ],
        "answer": 1,
        "explanation": "'~할 필요가 없다'는 don't/doesn't have to + 동사원형이야. 주어가 3인칭 단수(Tom/She)일 때는 doesn't have to를 써.",
    },
    {
        "q_type": "선택형",
        "num": 3,
        "points": 4,
        "area": "2과 · don't have to vs must not",
        "stem": "다음 두 문장의 의미 관계로 가장 알맞은 것은?",
        "box": "(가) You don't have to hurry.\n(나) You must not hurry.",
        "choices": [
            "① 두 문장은 완전히 같은 뜻이다.",
            "② (가)는 금지, (나)는 불필요를 뜻한다.",
            "③ (가)는 불필요(~할 필요 없다), (나)는 금지(~해서는 안 된다)를 뜻한다.",
            "④ (가)는 과거 사실, (나)는 미래 계획을 나타낸다.",
        ],
        "answer": 3,
        "explanation": "don't have to는 의무가 없음을 뜻하고, must not은 강한 금지를 나타내므로 뜻이 달라.",
    },
    {
        "q_type": "선택형",
        "num": 4,
        "points": 4,
        "area": "2과 · to부정사(목적) 문장 전환",
        "stem": "주어진 문장과 의미가 같은 것은?",
        "box": r'"Minji went to the bookstore to buy an English dictionary."',
        "choices": [
            "① Minji bought an English dictionary, so she went to the bookstore.",
            "② Minji went to the bookstore in order to buy an English dictionary.",
            "③ Minji didn't have to buy an English dictionary at the bookstore.",
            "④ Minji went to the bookstore because she had already bought it.",
        ],
        "answer": 2,
        "explanation": "목적의 to부정사(to buy)는 in order to buy나 so as to buy로 바꾸어 쓸 수 있어.",
    },
    {
        "q_type": "선택형",
        "num": 5,
        "points": 4,
        "area": "2과 · 본문 흐름 & 표현",
        "stem": "2과 본문 및 상황 맥락에서 새로운 도전이나 활동에 임할 때 가장 적절한 태도는?",
        "box": "",
        "choices": [
            "① 계획을 세우고 목적에 맞게 준비하며 꾸준히 실천한다.",
            "② 준비 없이 쉽게 포기하고 결과를 피한다.",
            "③ 다른 사람의 의견을 전혀 듣지 않고 독단적으로 행동한다.",
            "④ 실수가 생기면 원인을 파악하지 않고 덮어 둔다.",
        ],
        "answer": 1,
        "explanation": "2과 학습 포인트인 목적 의식과 성실한 준비 태도를 바탕으로 ①번이 가장 자연스러워.",
    },
    {
        "q_type": "선택형",
        "num": 6,
        "points": 4,
        "area": "5과 · 목적격 관계대명사",
        "stem": "다음 빈칸에 들어갈 수 있는 말로 가장 알맞은 것은?",
        "box": r"This is the picture __________ I took at the festival.",
        "choices": [
            "① who",
            "② whose",
            "③ which",
            "④ what",
        ],
        "answer": 3,
        "explanation": "선행사가 사물(the picture)이고 took의 목적어가 없는 불완전한 절이 이어지므로 목적격 관계대명사 which(또는 that)가 알맞아.",
    },
    {
        "q_type": "선택형",
        "num": 7,
        "points": 4,
        "area": "5과 · 목적격 관계대명사 생략",
        "stem": "다음 문장에서 생략할 수 있는 단어는?",
        "box": r'"The movie which we watched yesterday was really touching."',
        "choices": [
            "① The",
            "② which",
            "③ we",
            "④ really",
        ],
        "answer": 2,
        "explanation": "watched의 목적어 역할을 하는 목적격 관계대명사 which는 생략할 수 있어.",
    },
    {
        "q_type": "선택형",
        "num": 8,
        "points": 4,
        "area": "5과 · 사람 선행사 관계대명사",
        "stem": "두 문장을 한 문장으로 바꿀 때 빈칸에 알맞은 것은?",
        "box": "She is the artist. Everyone admires her.\n→ She is the artist __________ everyone admires.",
        "choices": [
            "① which",
            "② whom",
            "③ whose",
            "④ where",
        ],
        "answer": 2,
        "explanation": "선행사가 사람(the artist)이고 admires의 목적어가 없으므로 목적격 관계대명사 whom(또는 who, that)을 써.",
    },
    {
        "q_type": "선택형",
        "num": 9,
        "points": 4,
        "area": "5과 · 5형식 구문",
        "stem": "다음 중 어법상 옳은 문장은?",
        "box": "",
        "choices": [
            "① People call the city 'the City of Lights'.",
            "② People call 'the City of Lights' the city.",
            "③ We named to our dog Max.",
            "④ They made happy her.",
        ],
        "answer": 1,
        "explanation": "5형식 동사 call은 'call + 목적어 + 목적격 보어' 순서로 쓰며 전치사 to를 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "num": 10,
        "points": 4,
        "area": "5과 · 본문 지칭·내용 파악",
        "stem": "5과처럼 대상의 특징이나 역할, 의미를 설명하는 글을 읽을 때 가장 알맞은 방법은?",
        "box": "",
        "choices": [
            "① 대명사(it, they 등)가 가리키는 대상과 수식어구의 범위를 정확히 파악한다.",
            "② 접속사나 관계사는 모두 건너뛰고 동사만 읽는다.",
            "③ 문장 끝마침표와 상관없이 한 문단 전체를 한 문장으로 해석한다.",
            "④ 본문에 없는 배경지식을 사실처럼 단정한다.",
        ],
        "answer": 1,
        "explanation": "목적격 관계대명사절이 길어질 수 있으므로 수식받는 명사와 대명사의 지칭 대상을 정확히 잡는 것이 중요해.",
    },
    {
        "q_type": "선택형",
        "num": 11,
        "points": 4,
        "area": "6과 · 지각동사 + 동사원형/-ing",
        "stem": "다음 빈칸에 들어갈 말로 가장 알맞은 것은?",
        "box": r"I heard someone __________ my name in the hallway.",
        "choices": [
            "① call",
            "② to call",
            "③ called",
            "④ to calling",
        ],
        "answer": 1,
        "explanation": "지각동사 heard의 목적격 보어 자리에는 동사원형(call)이나 현재분사(calling)가 와. to부정사는 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "num": 12,
        "points": 4,
        "area": "6과 · 지각동사 오답 판별",
        "stem": "다음 중 지각동사의 쓰임이 어색한 것은?",
        "box": "",
        "choices": [
            "① We watched the players practice on the field.",
            "② I felt the ground shake for a moment.",
            "③ She saw him crossing the street.",
            "④ He listened to the bird to sing in the tree.",
        ],
        "answer": 4,
        "explanation": "지각동사(watch, feel, see, listen to) 뒤 목적격 보어에는 to sing이 아니라 sing 또는 singing이 와야 해.",
    },
    {
        "q_type": "선택형",
        "num": 13,
        "points": 4,
        "area": "6과 · so•••that 구문",
        "stem": "다음 빈칸에 들어갈 말로 가장 알맞은 것은?",
        "box": r"The box was __________ heavy __________ I couldn't carry it by myself.",
        "choices": [
            "① so / that",
            "② such / that",
            "③ too / that",
            "④ so / as",
        ],
        "answer": 1,
        "explanation": "'너무 ~해서 …하다'는 'so + 형용사/부사 + that + 주어 + 동사' 구문을 써.",
    },
        {
        "q_type": "선택형",
        "num": 14,
        "points": 4,
        "area": "6과 · so•••that ↔ too•••to",
        "stem": "주어진 문장과 같은 뜻이 되도록 빈칸에 알맞은 것은?",
        "box": "\"He was so tired that he couldn't study anymore.\"\n→ He was __________ tired __________ study anymore.",
        "choices": [
            "① so / to",
            "② too / to",
            "③ enough / to",
            "④ very / for",
        ],
        "answer": 2,
        "explanation": "'너무 ~해서 …할 수 없다'는 'too + 형용사/부사 + to부정사'로 바꾸어 쓸 수 있어.",
    },
    {
        "q_type": "선택형",
        "num": 15,
        "points": 4,
        "area": "6과 · 지각동사 & so•••that 복합",
        "stem": "빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?",
        "box": "I saw the train ( A ) so fast ( B ) I missed it.",
        "choices": [
            "① go / that",
            "② to go / that",
            "③ going / as",
            "④ gone / than",
        ],
        "answer": 1,
        "explanation": "(A) 지각동사 saw 뒤 목적격 보어로 동사원형 go, (B) '너무 ~해서 …하다'의 so ~ that이 자연스러워.",
    },

    {
        "q_type": "선택형",
        "num": 16,
        "points": 4,
        "area": "7과 · 현재완료(경험·계속·완료)",
        "stem": "다음 중 현재완료의 쓰임이 자연스러운 것은?",
        "box": "",
        "choices": [
            "① I have visited Jeju Island two years ago.",
            "② She has lived in Seoul since 2021.",
            "③ They have arrived yesterday evening.",
            "④ When have you finished your homework?",
        ],
        "answer": 2,
        "explanation": "since 2021처럼 과거 특정 시점부터 현재까지의 계속을 나타낼 때 현재완료가 자연스러워. two years ago, yesterday, When은 특정 과거를 나타내므로 현재완료와 함께 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "num": 17,
        "points": 4,
        "area": "7과 · 현재완료 용법 구별",
        "stem": "다음 문장의 밑줄 친 부분과 같은 용법으로 쓰인 것은?",
        "box": r"'Jisu **has broken** her leg, so she can't play basketball.'",
        "choices": [
            "① Have you ever eaten tacos?",
            "② I have known him for three years.",
            "③ Minho has gone to America. (그는 지금 여기에 없다)",
            "④ We have just finished our lunch.",
        ],
        "answer": 3,
        "explanation": "제시문은 다리가 부러진 과거의 일이 현재까지 영향을 미치는 '결과' 용법이야. ③번의 has gone to 역시 과거에 가서 현재 상태가 이어지는 '결과' 용법이야.",
    },
    {
        "q_type": "선택형",
        "num": 18,
        "points": 4,
        "area": "7과 · 의문사 + to부정사",
        "stem": "다음 빈칸에 들어갈 말로 가장 알맞은 것은?",
        "box": r"I don't know __________ to solve this math problem.",
        "choices": [
            "① how",
            "② why",
            "③ who",
            "④ whose",
        ],
        "answer": 1,
        "explanation": "'어떻게 ~할지(방법)'를 나타낼 때 how to + 동사원형을 써. why to do는 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "num": 19,
        "points": 4,
        "area": "7과 · 의문사 + to부정사 전환",
        "stem": "밑줄 친 부분을 바르게 고쳐 쓴 것은?",
        "box": r'"She asked me where to go."',
        "choices": [
            "① where I should go",
            "② where should I go",
            "③ what I should go",
            "④ how did I go",
        ],
        "answer": 1,
        "explanation": "'의문사 + to부정사'는 '의문사 + 주어 + should[can] + 동사원형'으로 풀어 쓰며 어순은 평서문 어순(주어 + 동사)이야.",
    },
    {
        "q_type": "선택형",
        "num": 20,
        "points": 4,
        "area": "7과 · 본문 내용·맥락 이해",
        "stem": "7과에서 경험이나 변화, 앞으로의 선택을 다루는 글을 읽을 때 가장 적절한 독해 방법은?",
        "box": "",
        "choices": [
            "① 시간 표지(since, for, already, yet 등)와 인물의 생각 변화를 연결하며 읽는다.",
            "② 첫 문장만 읽고 나머지 문단의 세부 정보는 무시한다.",
            "③ 시제 변화와 상관없이 모든 동사를 현재 시제로만 해석한다.",
            "④ 선택지의 키워드만 눈으로 스캔하고 문장 구조는 보지 않는다.",
        ],
        "answer": 1,
        "explanation": "현재완료와 의문사+to부정사가 쓰인 글에서는 시제·시간 단서와 인물 의도의 흐름을 함께 잡아야 정확히 이해할 수 있어.",
    },
    {
        "q_type": "선택형",
        "num": 21,
        "points": 4,
        "area": "used to · 과거 습관/상태",
        "stem": "다음 중 어법상 알맞은 문장은?",
        "box": "",
        "choices": [
            "① I used to ride a bike to school when I was ten.",
            "② Did she used to play the piano?",
            "③ He didn't used to like carrots.",
            "④ We using to go camping every summer.",
        ],
        "answer": 1,
        "explanation": "①번이 맞아. 의문문(Did)과 부정문(didn't) 뒤에는 동사원형 use to를 써야 해.",
    },
    {
        "q_type": "선택형",
        "num": 22,
        "points": 4,
        "area": "there used to be",
        "stem": "다음 빈칸에 들어갈 말로 가장 알맞은 것은?",
        "box": r"__________ a small bakery here, but now there is a cafe.",
        "choices": [
            "① There used to be",
            "② It used to be",
            "③ There used to have",
            "④ They used to be",
        ],
        "answer": 1,
        "explanation": "'과거에는 ~이 있었지만 지금은 없다'는 존재를 나타낼 때 there used to be를 써.",
    },
    {
        "q_type": "선택형",
        "num": 23,
        "points": 4,
        "area": "used to vs be used to",
        "stem": "밑줄 친 부분의 뜻이 나머지와 다른 하나는?",
        "box": "",
        "choices": [
            "① I used to drink milk every morning.",
            "② My dad used to smoke, but he quit.",
            "③ This wood is used to make tables.",
            "④ She used to live in Daejeon.",
        ],
        "answer": 3,
        "explanation": "①, ②, ④번은 '~하곤 했다 / ~였다'는 뜻이고, ③번(be used to + 동사원형)은 '~하는 데 사용되다'라는 뜻이야.",
    },

    # --- 논술형 24~25 (각 4점) ---
    {
        "q_type": "논술형",
        "num": 24,
        "points": 4,
        "area": "서술형 1 · so•••that & 지각동사 영작",
        "stem": "[서술형 1] 다음 조건을 모두 충족하여 한 문장의 영어로 쓰시오.",
        "box": "• 내용: 나는 동생이 너무 빨리 달리는 것을 보았다.\n• 조건 1: 지각동사(see의 과거형)와 목적격 보어(-ing 또는 동사원형)를 사용할 것\n• 조건 2: '너무 ~해서 …하다' 뜻의 so ~ that 구문을 포함할 것",
        "sample_answer": r"I saw my brother running so fast that I couldn't catch up with him. (또는 I saw my brother run so fast that he fell down.)",
        "explanation": "지각동사 saw + 목적어(my brother) + 목적격 보어(running 또는 run) 뒤에 so + 형용사/부사(fast) + that + 주어 + 동사 형태로 자연스럽게 이어 쓰면 정답으로 인정될 수 있어.",
    },
    {
        "q_type": "논술형",
        "num": 25,
        "points": 4,
        "area": "서술형 2 · there used to be & 현재완료 활용",
        "stem": "[서술형 2] 아래 상황을 바탕으로 두 문장을 영어로 작성하시오.",
        "box": "• 상황: 우리 동네에 예전에는 작은 서점이 있었지만 지금은 문을 닫았고, 나는 어릴 때부터 그곳에 가 본 적이 있다.\n• 조건: 첫 문장은 there used to be, 두 번째 문장은 현재완료(have/has + p.p.)를 활용할 것",
        "sample_answer": "1. There used to be a small bookstore in my neighborhood, but it closed.\n2. I have visited there since I was a child. (또는 I have been to that bookstore.)",
        "explanation": "첫 문장은 there used to be로 과거 존재와 현재 부재를 나타내고, 두 번째 문장은 have/has + p.p. 형태로 경험이나 계속을 나타내면 좋아.",
    },
]

if "idx" not in st.session_state:
    st.session_state.idx = 0
    st.session_state.score = 0
    st.session_state.submitted = False
    st.session_state.wrong_list = []

total = len(questions)

if st.session_state.idx < total:
    st.progress(st.session_state.idx / total)
    q = questions[st.session_state.idx]
    st.caption(f"진행: {st.session_state.idx + 1} / {total} 문항 | 현재 선택형 점수: {st.session_state.score} / 92점")

    header_label = f"[{q['num']}번 · {q['points']}점]" if q["q_type"] == "선택형" else f"[{q['area']} · {q['points']}점]"
    st.markdown(f'<div class="q-header">{header_label} ({q["area"]})</div>', unsafe_allow_html=True)
    st.markdown(f"{q['stem']}")

    if q["box"]:
        st.markdown(f'<div class="q-passage">{q["box"].replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)

    if q["q_type"] == "선택형":
        choice = st.radio("답안을 선택하세요:", q["choices"], index=None, key=f"radio_{st.session_state.idx}")

        if st.button("정답 확인", disabled=st.session_state.submitted):
            if choice is None:
                st.warning("선택지 ①~④ 중 하나를 먼저 골라 줘!")
            else:
                st.session_state.submitted = True
                selected_num = q["choices"].index(choice) + 1
                if selected_num == q["answer"]:
                    st.success(f"정답이야! (+{q['points']}점)")
                    st.session_state.score += q["points"]
                else:
                    st.error(f"틀렸어! 정답은 {circled[q['answer']]}번이야.")
                    st.session_state.wrong_list.append(q)
                st.info(f"해설: {q['explanation']}")
    else:
        user_essay = st.text_area("답안 작성란:", height=120, key=f"essay_{st.session_state.idx}")

        if st.button("모범 답안 및 해설 확인", disabled=st.session_state.submitted):
            if not user_essay.strip():
                st.warning("먼저 답안 작성란에 문장을 적어 봐!")
            else:
                st.session_state.submitted = True
                st.success("작성 완료! 아래 모범 답안과 해설로 직접 채점해 봐.")
                st.markdown(f"모범 답안:\n{q['sample_answer']}")
                st.info(f"해설: {q['explanation']}")
                if st.checkbox("이 서술형 문항도 오답 노트에 남기기", key=f"save_wrong_{st.session_state.idx}"):
                    st.session_state.wrong_list.append(q)

    if st.session_state.submitted:
        if st.button("다음 문항 ➔"):
            st.session_state.idx += 1
            st.session_state.submitted = False
            st.rerun()
else:
    st.progress(1.0)
    st.success(f"시험 종료! 선택형 획득 점수: {st.session_state.score} / 92점 (서술형 8점은 위 모범 답안으로 직접 채점)")

    if st.session_state.wrong_list:
        st.divider()
        st.subheader("📝 오답 노트")
        for w in st.session_state.wrong_list:
            title_txt = f"{w['num']}번 ({w['area']})" if w["q_type"] == "선택형" else f"{w['area']}"
            with st.expander(title_txt):
                st.markdown(f"{w['stem']}")
                if w["box"]:
                    st.markdown(w["box"].replace("\n", "  \n"))
                if w["q_type"] == "선택형":
                    st.write(f"정답: {w['choices'][w['answer'] - 1]}")
                else:
                    st.markdown(f"모범 답안:\n{w['sample_answer']}")
                st.write(f"해설: {w['explanation']}")

    if st.button("처음부터 다시 풀기"):
        st.session_state.idx = 0
        st.session_state.score = 0
        st.session_state.submitted = False
        st.session_state.wrong_list = []
        st.rerun()
