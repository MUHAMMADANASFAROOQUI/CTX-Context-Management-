import asyncio
from connection import config
from agents import Agent, RunContextWrapper, Runner, function_tool,trace
from pydantic import BaseModel
import rich

class BankAccount(BaseModel):
    account_number: str|int
    customer_name: str
    account_balance: float
    account_type: str

bank_account = BankAccount(
    account_number="ACC-789456",
    customer_name="Fatima Khan",
    account_balance= 75500.50,
    account_type="savings"
)

@function_tool
def get_user_info(wrapper: RunContextWrapper[BankAccount]):
    return f'Your bank account details are: {wrapper.context}'

bank_account_agent = Agent(
    name = "Bank Account Agent",
    instructions="You are a helpful assistant, always call the tool to get user's bank account details",
    tools=[get_user_info]
)

async def main():
    with trace("Bank Acount Agent"):
        result = await Runner.run(
            bank_account_agent, 
            # 'What is the user id', 
            'What are my bank account details?', 
            run_config=config,
            context = bank_account #Local context
            )
        rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())