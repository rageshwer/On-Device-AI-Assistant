# Part C · Where to pilot an on-device campus assistant

I would approach **BITS Pilani and Amrita** first. BITS has the strongest research score in this group. Amrita offers a useful setting for testing how an assistant handles questions about privacy and campus rules. Their scores differ by only 0.15 points, so I would contact both in the first round.

The proposed pilot lets students ask questions about a syllabus or handbook on their own device. A faculty team would check whether the answer is correct, whether the page reference supports it and whether the assistant declines questions the document cannot answer.

## How I picked the 25

I screened 35 institutions in the 2025 NIRF University top 100 with public evidence of AI teaching or research. The [AISHE directory](https://unnatbharatabhiyan.gov.in/public/uploads/aishe_codes/University%20Institution%20AISHE%20Code.pdf) lists nine as state private and 26 as private deemed universities in 2022–23. Each row links to the relevant directory page. This is a shortlist within that sample. It does not cover every private university in India.

| Feature | Weight | Why I used it |
|---|---:|---|
| Evidence of AI activity | 30% | A named centre gives me a team to approach for a pilot. A lab offers a place to test it. A course gives me a first group of users. |
| Teaching, learning and resources (TLR) | 30% | Faculty and teaching resources matter because someone needs to prepare documents, review answers and help students use the tool. |
| Research and professional practice (RPC) | 25% | A team with experience running studies and projects could help evaluate the assistant and investigate errors. |
| Outreach and inclusivity (OI) | 15% | A diverse student community makes it possible to test whether students with different backgrounds can find the same information. |

I assigned **100** for a named centre whose work includes AI, **80** for a documented lab and **60** for a course or degree alone. A lab course counts as a course unless the source also describes a facility. I scored the evidence in the linked page, so a lower score can reflect limited public information. A centre at a constituent campus is one possible partner. It does not establish university-wide adoption.

The other three scores come directly from the [NIRF University table](https://www.nirfindia.org/Rankings/2025/UniversityRanking.html) on a 0–100 scale. I matched the 2025 University rows by institute ID across [one public CSV](https://github.com/dunnarishi/nirf-ranking-insight-dashboard/blob/main/nirf_raw.csv) and [a second copy](https://github.com/sumeetcli/NIRF-Dashboard/blob/main/data/nirf_clean.csv). Both reproduce the same NIRF data. The [NIRF definitions](https://www.nirfindia.org/Home/Parameter) explain the components. I used AISHE IDs to check the institution type, including older names where applicable.

Run `python data/score.py` from the repository root. It reads `universities.csv`, adds the four weighted scores, sorts before rounding and writes the first 25 to `rankings.csv`. No packages or network access are needed.

For example, BITS scores 0.30 × 100 + 0.30 × 72.16 + 0.25 × 63.27 + 0.15 × 61.42 = **76.68** after rounding.

## Why these five came first

1. **[BITS Pilani](https://www.bits-pilani.ac.in/research/coe/) · 76.68**. APPCAIR is a direct contact for testing the assistant. Its university's research score of 63.27 leads the sample. I would ask the centre to compare answer accuracy across technical syllabi.
2. **[Amrita Vishwa Vidyapeetham](https://www.amrita.edu/center/cisai/) · 76.53**. Amrita scores 76.85 for teaching and 71.42 for inclusion, both higher than BITS. Its centre works on AI and cybersecurity, making it a good partner for testing local document handling.
3. **[KIIT](https://coir.kiit.ac.in/cirai/) · 74.86**. KIIT has the highest inclusion score in this group at 77.74. CIRAI works on language models. I would ask students to phrase the same policy question in different ways and check whether the assistant cites the same rule.
4. **[Manipal Academy of Higher Education](https://www.manipal.edu/mit-manipal) · 73.43**. The highest teaching score of 79.44 and a research score of 61.76 put Manipal fourth even with 80 points for its AI lab. MIT Manipal could start with a course handbook and compare results across student laptops.
5. **[Amity University Uttar Pradesh](https://www.amity.edu/noida/acai/some-ongoing-research.aspx) · 72.29**. Its Noida AI centre works across disciplines. Amity edges out VIT by 0.15 points because its teaching and inclusion scores offset VIT's research advantage. I would test whether students get accurate answers across two departments with different course rules.

The weights reflect my judgement. A change from lab to centre adds six points, enough to change the order. Before outreach I would verify who owns the pilot, what devices students have and whether the university has a budget. These scores cannot establish willingness to buy.
