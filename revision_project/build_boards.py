import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = "/home/user/bilingual-whiteboard-revision/Bilingual_Whiteboard_Revision_Skill/bilingual-whiteboard-revision/scripts"
sys.path.insert(0, SK)
from board_helpers import BoardScript  # noqa: E402

import boards_a, boards_b, boards_c  # noqa: E402

bs = BoardScript(os.path.join(HERE, "scenes.json"), os.path.join(HERE, "timeline.json"))

html = boards_a.build(bs) + boards_b.build(bs) + boards_c.build(bs)
warns = bs.validate_all(html)
for w in warns:
    print("WARN:", w)
open(os.path.join(HERE, "boards.html"), "w", encoding="utf-8").write(html)
print(f"boards.html written ({len(html)} bytes), {len(warns)} warnings")
