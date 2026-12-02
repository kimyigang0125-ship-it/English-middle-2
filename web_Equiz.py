import streamlit as st

st.set_page_config(page_title="동아(윤) 중2 영어 25제 실전 퀴즈", page_icon="📘")
st.title("📘 동아(윤정미) 중2 영어 실전 퀴즈 (선택형 23 · 논술형 2)")

questions = [
    # --- 선택형 1~23 ---
    {
        "q_type": "선택형",
        "unit": "Lesson 2 · to부정사(목적)",
        "question": "다음 빈칸에 들어갈 말로 가장 알맞은 것은?\n\nI got up early __________ the first train to Busan.",
        "choices": ["catch", "to catch", "catching", "caught"],
        "answer": 2,
        "explanation": "첫차를 타기 '위해서'라는 목적을 나타내므로 to + 동사원형(to catch)이 알맞아.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 2 · don't have to",
        "question": "다음 중 밑줄 친 표현이 옳은 문장은?",
        "choices": [
            "You don't have to bring your lunch tomorrow.",
            "Tom don't have to wash the dishes today.",
            "We not have to wear uniforms on Fridays.",
            "She doesn't has to go to the clinic now.",
        ],
        "answer": 1,
        "explanation": "'~할 필요가 없다'는 don't/doesn't have to + 동사원형이야. 주어가 3인칭 단수(Tom/She)일 때는 doesn't have to를 써.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 2 · don't have to vs must not",
        "question": "다음 두 문장의 의미 관계로 가장 알맞은 것은?\n\n(A) You don't have to hurry.\n(B) You must not hurry.",
        "choices": [
            "두 문장은 완전히 같은 뜻이다.",
            "(A)는 금지, (B)는 불필요를 뜻한다.",
            "(A)는 불필요(~할 필요 없다), (B)는 금지(~해서는 안 된다)를 뜻한다.",
            "(A)는 과거 사실, (B)는 미래 계획을 나타낸다.",
        ],
        "answer": 3,
        "explanation": "don't have to는 의무가 없음을 뜻하고, must not은 강한 금지를 나타내므로 뜻이 달라.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 2 · to부정사(목적) 문장 전환",
        "question": "주어진 문장과 의미가 같은 것은?\n\n"Minji went to the bookstore to buy an English dictionary."",
        "choices": [
            "Minji bought an English dictionary, so she went to the bookstore.",
            "Minji went to the bookstore in order to buy an English dictionary.",
            "Minji didn't have to buy an English dictionary at the bookstore.",
            "Minji went to the bookstore because she had already bought it.",
        ],
        "answer": 2,
        "explanation": "목적의 to부정사(to buy)는 in order to buy나 so as to buy로 바꾸어 쓸 수 있어.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 2 · 본문 흐름 & 표현",
        "question": "2과 본문·상황 맥락에서 새로운 도전이나 활동에 임할 때 가장 자연스러운 태도를 나타낸 것은?",
        "choices": [
            "계획을 세우고 목적에 맞게 준비하며 꾸준히 실천한다.",
            "준비 없이 무조건 포기하고 결과를 피한다.",
            "다른 사람의 의견을 전혀 듣지 않고 독단적으로 행동한다.",
            "실수가 생기면 원인을 파악하지 않고 덮어 둔다.",
        ],
        "answer": 1,
        "explanation": "2과 학습 포인트인 목적 의식과 성실한 준비 태도를 바탕으로 1번이 가장 자연스러워.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 5 · 목적격 관계대명사",
        "question": "빈칸에 들어갈 수 있는 말로 알맞은 것은?\n\nThis is the picture __________ I took at the festival.",
        "choices": ["who", "whose", "which", "what"],
        "answer": 3,
        "explanation": "선행사가 사물(the picture)이고 took의 목적어가 없는 불완전한 절이 이어지므로 목적격 관계대명사 which(또는 that)가 알맞아.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 5 · 목적격 관계대명사 생략",
        "question": "다음 문장에서 생략할 수 있는 단어는?\n\n"The movie which we watched yesterday was really touching."",
        "choices": ["The", "which", "we", "really"],
        "answer": 2,
        "explanation": "watched의 목적어 역할을 하는 목적격 관계대명사 which는 생략할 수 있어.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 5 · 사람 선행사 관계대명사",
        "question": "두 문장을 한 문장으로 바꿀 때 빈칸에 알맞은 것은?\n\nShe is the artist. Everyone admires her.\n→ She is the artist __________ everyone admires.",
        "choices": ["which", "whom", "whose", "where"],
        "answer": 2,
        "explanation": "선행사가 사람(the artist)이고 admires의 목적어가 없으므로 목적격 관계대명사 whom(또는 who, that)을 써.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 5 · 5형식 구문",
        "question": "다음 중 어법상 옳은 문장은?",
        "choices": [
            "People call the city 'the City of Lights'.",
            "People call 'the City of Lights' the city.",
            "We named to our dog Max.",
            "They made happy her.",
        ],
        "answer": 1,
        "explanation": "5형식 동사 call은 'call + 목적어 + 목적격 보어' 순서로 쓰며 전치사 to를 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 5 · 본문 지칭·내용 파악",
        "question": "5과처럼 대상의 특징이나 역할, 의미를 설명하는 글에서 독해할 때 주의해야 할 점으로 가장 알맞은 것은?",
        "choices": [
            "대명사(it, they 등)가 가리키는 대상과 수식어구의 범위를 정확히 파악한다.",
            "접속사나 관계사는 모두 건너뛰고 동사만 읽는다.",
            "문장 끝마침표와 상관없이 한 문단 전체를 한 문장으로 해석한다.",
            "본문에 없는 배경지식을 사실처럼 단정한다.",
        ],
        "answer": 1,
        "explanation": "목적격 관계대명사절이 길어질 수 있으므로 수식받는 명사와 대명사의 지칭 대상을 정확히 잡는 것이 중요해.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 6 · 지각동사 + 동사원형/-ing",
        "question": "빈칸에 들어갈 말로 알맞은 것은?\n\nI heard someone __________ my name in the hallway.",
        "choices": ["call", "to call", "called", "to calling"],
        "answer": 1,
        "explanation": "지각동사 heard의 목적격 보어 자리에는 동사원형(call)이나 현재분사(calling)가 와. to부정사는 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 6 · 지각동사 오답 판별",
        "question": "다음 중 지각동사 용법이 어색한 문장은?",
        "choices": [
            "We watched the players practice on the field.",
            "I felt the ground shake for a moment.",
            "She saw him crossing the street.",
            "He listened to the bird to sing in the tree.",
        ],
        "answer": 4,
        "explanation": "지각동사(watch, feel, see, listen to) 뒤 목적격 보어에는 to sing이 아니라 sing 또는 singing이 와야 해.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 6 · so•••that 구문",
        "question": "빈칸에 들어갈 말로 가장 알맞은 것은?\n\nThe box was __________ heavy __________ I couldn't carry it by myself.",
        "choices": [
            "so / that",
            "such / that",
            "too / that",
            "so / as",
        ],
        "answer": 1,
        "explanation": "'너무 ~해서 …하다'는 'so + 형용사/부사 + that + 주어 + 동사' 구문을 써.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 6 · so•••that ↔ too•••to",
        "question": "다음 문장과 같은 뜻이 되도록 빈칸에 알맞은 것은?\n\n"He was so tired that he couldn't study anymore."\n→ He was __________ tired __________ study anymore.",
        "choices": [
            "so / to",
            "too / to",
            "enough / to",
            "very / for",
        ],
        "answer": 2,
        "explanation": "'너무 ~해서 …할 수 없다'는 'too + 형용사/부사 + to부정사'로 바꾸어 쓸 수 있어.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 6 · 지각동사 & so•••that 복합",
        "question": "빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?\n\nI saw the train __________ so fast __________ I missed it.",
        "choices": [
            "go / that",
            "to go / that",
            "going / as",
            "gone / than",
        ],
        "answer": 1,
        "explanation": "(A) 지각동사 saw 뒤 목적격 보어로 동사원형 go, (B) '너무 ~해서 …하다'의 so ~ that이 자연스러워.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 7 · 현재완료(경험·계속·완료)",
        "question": "다음 중 현재완료의 쓰임이 자연스러운 문장은?",
        "choices": [
            "I have visited Jeju Island two years ago.",
            "She has lived in Seoul since 2021.",
            "They have arrived yesterday evening.",
            "When have you finished your homework?",
        ],
        "answer": 2,
        "explanation": "since 2021처럼 과거 특정 시점부터 현재까지의 계속을 나타낼 때 현재완료가 자연스러워. two years ago, yesterday, When은 특정 과거를 나타내므로 현재완료와 함께 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 7 · 현재완료 용법 구별",
        "question": "다음 문장의 밑줄 친 부분과 같은 용법으로 쓰인 것은?\n\n"Jisu has broken her leg, so she can't play basketball."",
        "choices": [
            "Have you ever eaten tacos?",
            "I have known him for three years.",
            "Minho has gone to America. (그는 지금 여기에 없다)",
            "We have just finished our lunch.",
        ],
        "answer": 3,
        "explanation": "제시문은 다리가 부러진 과거의 일이 현재까지 영향을 미치는 '결과' 용법이야. 3번의 has gone to 역시 과거에 가서 현재 상태가 이어지는 '결과' 용법이야.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 7 · 의문사 + to부정사",
        "question": "빈칸에 들어갈 말로 가장 알맞은 것은?\n\nI don't know __________ to solve this math problem.",
        "choices": ["how", "why", "who", "whose"],
        "answer": 1,
        "explanation": "'어떻게 ~할지(방법)'를 나타낼 때 how to + 동사원형을 써. why to do는 쓰지 않아.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 7 · 의문사 + to부정사 전환",
        "question": "밑줄 친 부분을 바르게 고쳐 쓴 것은?\n\n"She asked me where to go."",
        "choices": [
            "where I should go",
            "where should I go",
            "what I should go",
            "how did I go",
        ],
        "answer": 1,
        "explanation": "'의문사 + to부정사'는 '의문사 + 주어 + should[can] + 동사원형'으로 풀어 쓰며 어순은 평서문 어순(주어 + 동사)이야.",
    },
    {
        "q_type": "선택형",
        "unit": "Lesson 7 · 본문 내용·맥락 이해",
        "question": "7과에서 경험이나 변화, 앞으로의 선택을 다루는 글을 읽을 때 가장 적절한 독해 방법은?",
        "choices": [
            "시간 표지(since, for, already, yet 등)와 인물의 생각 변화를 연결하며 읽는다.",
            "첫 문장만 읽고 나머지 문단의 세부 정보는 무시한다.",
            "시제 변화와 상관없이 모든 동사를 현재 시제로만 해석한다.",
            "선택지의 키워드만 눈으로 스캔하고 문장 구조는 보지 않는다.",
        ],
        "answer": 1,
        "explanation": "현재완료와 의문사+to부정사가 쓰인 글에서는 시제·시간 단서와 인물 의도의 흐름을 함께 잡아야 정확히 이해할 수 있어.",
    },
    {
        "q_type": "선택형",
        "unit": "used to · 과거 습관/상태",
        "question": "다음 중 어법상 알맞은 문장은?",
        "choices": [
            "I used to ride a bike to school when I was ten.",
            "Did she used to play the piano?",
            "He didn't used to like carrots.",
            "We using to go camping every summer.",
        ],
        "answer": 1,
        "explanation": "1번이 맞아. 의문문(Did)과 부정문(didn't) 뒤에는 동사원형 use to를 써야 해.",
    },
    {
        "q_type": "선택형",
        "unit": "there used to be",
        "question": "다음 빈칸에 들어갈 말로 가장 알맞은 것은?\n\n__________ a small bakery here, but now there is a cafe.",
        "choices": [
            "There used to be",
            "It used to be",
            "There used to have",
            "They used to be",
        ],
        "answer": 1,
        "explanation": "'과거에는 ~이 있었지만 지금은 없다'는 존재를 나타낼 때 there used to be를 써.",
    },
    {
        "q_type": "선택형",
        "unit": "used to vs be used to",
        "question": "밑줄 친 부분의 뜻이 나머지와 다른 하나는?",
        "choices": [
            "I used to drink milk every morning.",
            "My dad used to smoke, but he quit.",
            "This wood is used to make tables.",
            "She used to live in Daejeon.",
        ],
        "answer": 3,
        "explanation": "1, 2, 4번은 '~하곤 했다 / ~였다'는 뜻이고, 3번(be used to + 동사원형)은 '~하는 데 사용되다'라는 뜻이야.",
    },

    # --- 논술형 24~25 ---
    {
        "q_type": "논술형",
        "unit": "서술형 1 · so•••that & 지각동사 영작",
        "question": (
            "[논술형 1] 다음 조건을 모두 충족하여 한 문장의 영어로 쓰시오.\n"
            "- 내용: 나는 동생이 너무 빨리 달리는 것을 보았다.\n"
            "- 조건 1: 지각동사(see의 과거형)와 목적격 보어(-ing 또는 동사원형)를 사용할 것\n"
            "- 조건 2: '너무 ~해서 …하다' 뜻의 so ~ that 구문을 포함할 것"
        ),
        "sample_answer": "I saw my brother running so fast that I couldn't catch up with him. (또는 I saw my brother run so fast that he fell down.)",
        "explanation": "지각동사 saw + 목적어(my brother) + 목적격 보어(running 또는 run) 뒤에 so + 형용사/부사(fast) + that + 주어 + 동사 형태로 자연스럽게 이어 쓰면 정답으로 인정될 수 있어.",
    },
    {
        "q_type": "논술형",
        "unit": "서술형 2 · there used to be & 현재완료 활용",
        "question": (
            "[논술형 2] 아래 상황을 바탕으로 '과거에 있었지만 지금은 사라진 것'과 '현재완료 시제'를 각각 한 문장씩 영어로 작성하시오.\n"
            "- 상황: 우리 동네에 예전에는 작은 서점이 있었지만 지금은 문을 닫았고, 나는 어릴 때부터 그곳에 가 본 적이 있다."
        ),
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
    st.caption(f"문항: {st.session_state.idx + 1} / {total} ({q['q_type']}) | 선택형 정답 수: {st.session_state.score}")
    st.subheader(q["unit"])
    st.markdown(q["question"].replace("\n", "  \n"))

    if q["q_type"] == "선택형":
        choice = st.radio("정답을 선택하세요:", q["choices"], index=None, key=f"radio_{st.session_state.idx}")

        if st.button("정답 확인", disabled=st.session_state.submitted):
            if choice is None:
                st.warning("보기를 먼저 선택해 줘!")
            else:
                st.session_state.submitted = True
                selected_num = q["choices"].index(choice) + 1
                if selected_num == q["answer"]:
                    st.success("정답이야! 👏")
                    st.session_state.score += 1
                else:
                    st.error(f"틀렸어! 정답은 {q['answer']}번이야.")
                    st.session_state.wrong_list.append(q)
                st.info(f"해설: {q['explanation']}")
    else:
        user_essay = st.text_area("여기에 답안을 작성해 보세요:", height=120, key=f"essay_{st.session_state.idx}")

        if st.button("모범 답안 및 해설 보기", disabled=st.session_state.submitted):
            if not user_essay.strip():
                st.warning("먼저 답안을 적어 본 뒤 확인해 보자!")
            else:
                st.session_state.submitted = True
                st.success("작성 완료! 아래 모범 답안과 해설로 직접 채점해 봐.")
                st.markdown(f"모범 답안:\n{q['sample_answer']}")
                st.info(f"해설: {q['explanation']}")
                if st.checkbox("이 논술형 문제도 오답 노트에 저장하기", key=f"save_wrong_{st.session_state.idx}"):
                    st.session_state.wrong_list.append(q)

    if st.session_state.submitted:
        if st.button("다음 문항 ➔"):
            st.session_state.idx += 1
            st.session_state.submitted = False
            st.rerun()
else:
    st.progress(1.0)
    st.success(f"25문항을 모두 풀었어! 선택형 점수: {st.session_state.score} / 23")

    if st.session_state.wrong_list:
        st.divider()
        st.subheader("📝 오답 노트")
        for w in st.session_state.wrong_list:
            with st.expander(f"[{w['q_type']}] {w['unit']}"):
                st.markdown(w["question"].replace("\n", "  \n"))
                if w["q_type"] == "선택형":
                    st.write(f"정답: {w['answer']}번 ({w['choices'][w['answer'] - 1]})")
                else:
                    st.markdown(f"모범 답안:\n{w['sample_answer']}")
                st.write(f"해설: {w['explanation']}")

    if st.button("처음부터 다시 풀기"):
        st.session_state.idx = 0
        st.session_state.score = 0
        st.session_state.submitted = False
        st.session_state.wrong_list = []
        st.rerun()