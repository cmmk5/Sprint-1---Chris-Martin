from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict, Any

class AccCrit:
    id: str
    story_id: int
    name: str
    given: str
    when: str
    then: str
    status: str = "progress"

    def val(self) -> List[str]:

        error = []
        if not self.given.strip():
            error.append(f"{self.id}: missing 'Given'")
        if not self.when.strip():
            error.append(f"{self.id}: missing 'When'")
        if not self.then.strip():
            error.append(f"{self.id}: missing 'Then'")

        return error

    def gwt_block(self) -> str:

        gwt = [
            f"**Given** {self.given}".strip(),
            f"**When** {self.when}".strip(),
            f"**Then** {self.then}".strip(),

        ]
        return "<br>".join(gwt)
                  
            

class Ustory:

    id: str
    name: str
    desc: str
    prio: str
    ac: List[AccCrit] = field(default_factory=list)

    def table(self) -> List[str]:
        return [
            str(self.id), self.name, self.desc, self.prio

        ]

def game_table() -> List[Ustory]:

    story: Dict[int, Ustory] = {

        1: Ustory(
            id=1,
            name"Board Size",
            desc="Please select board size from 3-10",

        ),

        2: Ustory(
            id=2,
            name="Game Mode",
            desc="Simple or General game",

        ),

        3: Ustory(
            id=3,
            name="New Game",
            desc="Starting New Game",

        ),

        4: Ustory(
            id=4,
            name="Move in simple game",
            desc="Place S or O in selected spot",

        ),

        5: Ustory(
            id=5,
            name="Game Over",
            desc="The Game Has Ended",

        ),

        6: Ustory(
            id=6,
            name="Move in General Game",
            desc="Place S or O in selected spot",

        ),

        7: Ustory(
            id=7,
            name="Game Over",
            desc="The Game Has Ended",

        ),
    }

    ac_list: List[AccCrit] = [
        
        AccCrit(
            id="1.1", story_id=1, name="Valid size between 3-10 selected",
            given="Game screen is correct",
            when="User selects a valid game size",
            then="User seleected size is shown correctly in UI",
            status="progress",
        ),
        AccCrit(
            id="1.2", story_id=1, name="Invalid size",
            given="Game screen is incorrect",
            when="User selected invalid game size",
            then="User must select valid size before starting",
            status="progess",
        ),

        
        AccCrit(
            id="2.1", story_id=2, name="Choose Game Mode",
            given="Valid Game Mode Selected",
            when="Player chooses Simple or General",
            then="Game Mode is correctly displayed",
            status="progress",
        ),
        AccCrit(
            id="2.2", story_id=2, name="Mode",
            given="Mode is selected",
            when="Correct Mode game starts",
            then="Simple or Genereal Game has begun",
            status="progress",
        ),

        
        AccCrit(
            id="3.1", story_id=3, name="Start of a New Game",
            given="Size and Mode are Valid",
            when="New Game is selected",
            then="Game with empty board is displayed",
            status="progress",
        ),
        AccCrit(
            id="3.2", story_id=3, name="End of a Game, New Game started",
            given="Previous Game has ended",
            when="User starts New Game",
            then="Board is cleared and new game begins",
            status="progress",
        ),

        
        AccCrit(
            id="4.1", story_id=4, name="Move is Valid",
            given="User's Turn",
            when="S or O is selected in empty space",
            then="Letter is displayed in clicked empty space",
            status="progress",
        ),

        
        AccCrit(
            id="5.1", story_id=5, name="Win Game",
            given="SOS is displayed withing 3 spaces that are connected",
            when="The user has selected empty space",
            then="Winner or Loser is displayed",
            status="progress",
        ),
        

        AccCrit(
            id="6.1", story_id=6, name="Move is Valid",
            given="User's Turn",
            when="S or O is selected in empty space",
            then="Letter is displayed in clicked empty space",
            status="progress",
        ),
        AccCrit(
            id="6.2", story_id=6, name="SOS is scored",
            given="SOS in 3 spaces in a row, can overlap",
            when="SOS in 3 spaces in a row that are connected",
            then="Each SOS is counted once",
            status="progress",
        ),

        
        AccCrit(
            id="7.1", story_id=7, name="End of Game",
            given="General Game Mode",
            when="Every Space is Filled",
            then="Game is over and Winner/Loser/Draw is displayed",
            status="progress",
        ),
        AccCrit(
            id="7.2", story_id=7, name="Scoreboard",
            given="General Game is Over",
            when="Scores Displayed",
            then="Scores are Displayed and Winner/Loser/Draw is for each User",
            status="progress",
        ),
    ]

    for ac in ac_lsit:
        story[ac.story_id].ac.append(ac)

    return [story[i] for i in sorted(story.keys())]

def main() -> None:
    story = game_table()

    print(" SOS Game Sprint 1")

if __name__ == "__main__":
    main()
