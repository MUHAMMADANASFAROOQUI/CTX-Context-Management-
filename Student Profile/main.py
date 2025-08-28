import asyncio
from connection import config
from agents import Agent, RunContextWrapper, Runner, function_tool,trace
from pydantic import BaseModel
import rich

class StudentProfile(BaseModel):
    student_id: str | int
    student_name: str
    current_semester: int
    total_courses: int

student = StudentProfile(
    student_id= "STU-456",
    student_name= "Hassan Ahmed",
    current_semester= 4,
    total_courses= 5
)


@function_tool
def get_studentprofile_info(wrapper: RunContextWrapper[StudentProfile]):
    return f'Your profile details are: {wrapper.context}'

student_agent = Agent(
    name = "Student Profile Agent",
    instructions="You are a helpful assistant, always call the tool to get students's profile information",
    tools=[get_studentprofile_info]
)

async def main():
    with trace("Student Profile Agent"):
        result = await Runner.run(
            student_agent, 
            # 'What is the user id', 
            'Show me my profile details', 
            run_config=config,
            context = student #Local context
            )
        rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())