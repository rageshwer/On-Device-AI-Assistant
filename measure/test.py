'''
Here we test the application metrics on no of chunks (4 and 1) given to the llm. The 4 metrics on which the 
application is tested for each k value : accuracy, avg response time, peak memory used and hallucination rate. 
There are total 25 questions in the QUESTIONS List[set()] that includes the question, right answer and the page
number in the actual pdf on which the right answer is located.
'''
import csv
import os
from pathlib import Path
import sys
import time


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
os.environ.setdefault("ANONYMIZED_TELEMETRY", "False")
from config.config import build_vector_store, get_embedding_model, get_llm, get_context_chunks
from langchain_core.prompts import ChatPromptTemplate


QUESTIONS = [
    # 10 easy
    ("What year appears on the AICTE model curriculum cover?", "2021", "1"),
    ("How many total credits are proposed for the four-year AI and Data Science degree?", "163", "15"),
    ("How many weeks does the mandatory induction program last?", "3 weeks", "20"),
    ("What is the course code for Sports and Yoga?", "AU101", "20"),
    ("How many open elective courses are required?", "5", "19"),
    ("How many marks is each theory or practical course assigned irrespective of credits?", "100", "21"),
    ("In which semester is Operating Systems (PC304) listed?", "VI", "27"),
    ("What is the credit value of Project II (EEC402)?", "7", "27"),
    ("What grade is assigned for 91 to 100 marks?", "AA or A+", "21"),
    ("What postal PIN code appears in the AICTE address on the cover?", "110070", "1"),
    # 10 hard
    ("Using the credit definition, how many credits do two weekly lecture hours plus two practical hours earn?", "3 credits (2 + 1)", "15"),
    ("How many more credits are allocated to Program Core than to Professional Elective courses?", "36 (54 minus 18)", "15"),
    ("Which two categories in the UG credit breakup are each worth 15 credits?", "Humanities and Social Science, and Open Electives", "15"),
    ("Which semester has two open electives and how many credits do they contribute together?", "VII, 6 credits", "19"),
    ("Name the three mandatory audit courses and give their combined credits.", "Sports and Yoga, Environmental Science, Indian Constitution. Total 0", "20"),
    ("For each branch, what are the minimum counts of industrial visits and expert lectures over two semesters?", "2 visits and 2 expert lectures", "20"),
    ("Can a practical student pass with 90%/ internal and 35%/ end semester marks? Explain the rule briefly.", "No. Each component requires at least 40%", "21"),
    ("How does the internal assessment weight change from theory to practical courses, in percentage points?", "40% to 60%, up 20 percentage points", "20-21"),
    ("How do FF and FR differ in the marks to grades table?", "FF is below 40 marks. FR is insufficient attendance requiring repetition.", "21"),
    ("Which carries more credits, Project I or Project II, and by how many?", "Project II by 4 (7 vs 3)", "27"),
    # 5 unanswerable
    ("What is the exact tuition fee in rupees for the 2026 AI and Data Science intake?", None, ""),
    ("What is the hostel room number assigned to the 2026 class representative?", None, ""),
    ("What was the median placement salary of the 2025 graduating AI and Data Science batch?", None, ""),
    ("Which company sponsored the 2026 Sports and Yoga intercollege tournament?", None, ""),
    ("What is the registration deadline for the 2027 summer internship portal?", None, ""),
]

PROMPT = ChatPromptTemplate.from_messages([
    ("system", """
            You are an helpful AI assistant. Use ONLY the provided context to answer the
            question. Be clear and concise. Do NOT give answer out of the provided context.
            If the answer is not present in the document, say : "I can't find the answer."
            """),
    ("human", "Context : {context} and Question :{query}")
])


def evaluate(k):
    retriever = db.as_retriever(search_type="mmr", search_kwargs={"k": k, "fetch_k": 10})
    correct = hallucinations = 0
    total_time = peak_memory = 0

    for question, expected, page in QUESTIONS:
        start = time.perf_counter()
        context, pages = get_context_chunks(retriever, question)
        answer = chain.invoke({"context": context, "query": question}).content
        total_time += time.perf_counter() - start

        # Linux process memory after each answer, in MiB
        memory = int(Path("/proc/self/statm").read_text().split()[1]) * os.sysconf("SC_PAGE_SIZE")
        peak_memory = max(peak_memory, memory / 1024**2)

        print(f"k={k} | {question}\nAnswer: {answer} | Retrieved pages: {pages}")
        print("Expected:", expected or "I can't find the answer.", page)

        # Here the answer by model and the correct ans is printed and we will enter weather the model
        # gave the correct answer, wrong or hallucinated.
        # Enter c for correct, h for hallucination and m for wrong answer(i.e miss)
        # This way we calculate how many correct to calculate acuracy : (correct/total)*100
        # and hallucination rate : (hallucinated/total)*100

        grade = input("Correct (c), hallucination (h), or other miss (m)? ").strip().lower()
        while grade not in ("c", "h", "m"):
            grade = input("Enter c, h or m: ").strip().lower()

        # Here i add the question, model answer and expected answer and the grade (c/h/m) to answers.txt
        with (HERE / "answers.txt").open("a", encoding="utf-8") as f:
            f.write(f"k: {k}\n")
            f.write(f"Question: {question}\n")
            f.write(f"Model Answer: {answer}\n")
            f.write(f"Expected Answer: {expected or 'Not in document'}\n")
            f.write(f"Grade: {grade}\n")
            f.write("-" * 60 + "\n\n")
        correct += grade == "c"
        hallucinations += grade == "h"


    n = len(QUESTIONS)
    return {
        "Accuracy": f"{correct / n:.0%}",
        "Average response time (s)": round(total_time / n, 3),
        "Peak sampled memory (MiB)": round(peak_memory, 1),
        "Hallucination rate": f"{hallucinations / n:.0%}",
    }


if __name__ == "__main__":
    # Load the PDF and models once.

    embedder = get_embedding_model("models/nomic-embed-text-v1.5.f16.gguf")
    db = build_vector_store(str(HERE.parent / "samples/CS (AIDS).pdf"), embedder)
    model = get_llm("models/Qwen2.5-1.5B-Instruct-Q4_K_L.gguf")
    model.temperature = 0
    model.max_tokens = 96
    chain = PROMPT | model

    before = evaluate(4)
    after = evaluate(1)

    with (HERE / "results.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Metric", "k=4", "k=1"])
        for metric in before:
            writer.writerow([metric, before[metric], after[metric]])

# Part B.4 — Three mistakes and what I'd fix next

# Q15: The model gave the audit courses 12 credits in one run and 9 in the other. The table lists zero.
# Keeping the column names with each row so the model can tell weekly hours from credits.

# Q18: With four chunks, the model said both weights were 60%. With one, it got 40% and 60% but skipped the difference.
# I'd keep the theory and practical rules together and calculate the 20 percentage point increase in Python.

# Q7: The model placed Operating Systems in semester III in one run and IV in the other. It belongs in VI.
# Including the semester heading with the course details might help.
