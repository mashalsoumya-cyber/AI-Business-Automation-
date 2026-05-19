from src.agents.email_agent import generate_email
from src.agents.task_agent import create_task_plan
from src.agents.meeting_agent import summarize_meeting

def run_business_workflow(user_goal):
    task_plan = create_task_plan(user_goal)

    email = generate_email(
        purpose=f"Business update regarding {user_goal}",
        receiver="Management Team",
        tone="Professional"
    )

    meeting_summary = summarize_meeting(
        f"Discussion about {user_goal} and implementation strategy."
    )

    return {
        "task_plan": task_plan,
        "email": email,
        "meeting_summary": meeting_summary
    }