import asyncio
from connection import config
from agents import Agent, RunContextWrapper, Runner, function_tool,trace
from pydantic import BaseModel
import rich

class LibraryBook(BaseModel):
    book_id: str | int
    book_title: str 
    author_name: str
    is_available: bool
    
library_book = LibraryBook(
    book_id="BOOK-123",
    book_title="Python Programming",
    author_name="John Smith",
    is_available=True
)

@function_tool
def get_librarybook_info(wrapper: RunContextWrapper[LibraryBook]):
    return f"The Library's Book Information are: {wrapper.context}"

student_agent = Agent(
    name = "Library Book Agent",
    instructions="You are a helpful assistant, always call the tool to get libary book information",
    tools=[get_librarybook_info]
)

async def main():
    with trace("Library Book Agent"):
        result = await Runner.run(
            student_agent, 
            # 'What is the user id', 
            'Give me the information about this book', 
            run_config=config,
            context = library_book #Local context
            )
        rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())