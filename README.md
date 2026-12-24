# u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d

[![make.fun](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/dankurniaone/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/dankurniaone/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

Entry for [Caught Red-Pawed: The Guilty Dog Christmas Picture Contest](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d) on make.fun.

He was found standing next to the Christmas dinner with a mouthful of stuffing and gravy paw prints trailing across the tablecloth. The face says he has never seen this table before in his life.

`entry.png` (1024×576) is a photo composite built locally with Pillow and OpenCV. No image generation was used. The dog was cut out of one real photograph and placed in front of another. The table photo was flipped so the candelabra sits opposite the dog, the paw prints on the runner were painted in and blurred to match the cloth, and both photos got a small saturation and contrast lift.

Sources, both from Wikimedia Commons:

- Dog: ["2016-366-124 \"It Wasn't Me!\" (26710345282).jpg"](https://commons.wikimedia.org/wiki/File:2016-366-124_%22It_Wasn%27t_Me!%22_(26710345282).jpg) by cogdogblog, licensed [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). Head, chest and front legs cut out; the stuffing in his mouth is from the original photo.
- Christmas dinner table: ["Christmas Eve dinner table with Christmas food 01.jpg"](https://commons.wikimedia.org/wiki/File:Christmas_Eve_dinner_table_with_Christmas_food_01.jpg) by Chris Olszewski, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Flipped horizontally and cropped to 16:9.

Because the table photo is share-alike, the composite `entry.png` is shared under CC BY-SA 4.0 as well. The code in this repo stays under the MIT license in `LICENSE`.

`main.py` copies the committed `entry.png` to the judge path using only the standard library. It writes to `MAKEFUN_OUTPUT_DIR` when that is set, and also tries `/output` and `./output`, guarding each path so one unwritable location does not stop the others.
