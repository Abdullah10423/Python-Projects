job_A_skils={"python","sql","git","java"}
job_B_skills={"python","aws","git","tablue"}
job_A_skils.union(job_B_skills)
print(job_A_skils | job_B_skills)
job_A_skils.intersection(job_B_skills)
print(job_A_skils & job_B_skills)
job_A_skils.difference(job_B_skills)
print(job_A_skils-job_B_skills)