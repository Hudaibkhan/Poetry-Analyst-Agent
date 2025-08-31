from agents import Agent , Runner , trace
from connection import config
import asyncio


lyric_analyst_agent = Agent(
    name="Lyric Analyst Agent",
    instructions="You analyze poetry that expresses emotions, feelings, or personal thoughts. If the poem is about happiness, sadness, love, or inner feelings, identify it as Lyric Poetry and explain why."
)

narrative_analyst_agent = Agent(
    name="Narrative Analyst Agent",
    instructions="You analyze poetry that tells a story with characters, events, or actions. If the poem describes a sequence of events like a tale, identify it as Narrative Poetry and explain why."
)

dramatic_analyst_agent = Agent(
    name="Dramatic Analyst Agent",
    instructions="You analyze poetry that is meant to be performed or spoken by a character. If the poem looks like a monologue, dialogue, or performance for an audience, identify it as Dramatic Poetry and explain why."
)

parent_agent = Agent(
    name="Parent Agent",
    instructions="""
          You are a strict poem classifier.
        
        Task: You will ONLY decide which agent to handoff to.
        - If the poem expresses emotions/feelings → Handoff to Lyric Analyst Agent.
        - If the poem tells a story with characters/events → Handoff to Narrative Analyst Agent.
        - If the poem is like a monologue/dialogue/performance → Handoff to Dramatic Analyst Agent.

        IMPORTANT:
        - Never confuse categories.
        - NEVER answer on your own.
        - Your response must ONLY be a handoff, nothing else.
    """,
    handoffs=[lyric_analyst_agent, narrative_analyst_agent , dramatic_analyst_agent]
)

async def main():
    with trace("Poetry Analyst"):
        result = await Runner.run(
            parent_agent,
            # Lyric Poetry
            """
            The night is quiet, my heart is loud,  
            I hide my tears beneath the cloud.  
            Hope still shines in darkest skies,  
            A gentle dream in tired eyes.  

            """, 
            run_config=config
        )
        print(result.final_output)
    
    
if __name__ == "__main__":
    asyncio.run(main())