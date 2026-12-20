# Does a 3D viewer transfer more data than a product video?

In this fictional shop, a customer who opens the 3D viewer downloads 3,760 kB of product media. Someone who plays the video uses 1,740 kB. Across 1,000 visits, the 3D option can still transfer less data if fewer people open it.

| Scenario | Up front on each visit | Extra on opening | Opens per 1,000 visits | Total for 1,000 visits |
|---|---:|---:|---:|---:|
| 3D after a tap | 160 kB | 3,600 kB | 100 | 520 MB |
| Video after a tap | 140 kB | 1,600 kB | 300 | 620 MB |
| Same 3D after a tap | 160 kB | 3,600 kB | 128 | 620.8 MB |
| All 3D files on entry | 3,760 kB | 0 kB | Any | 3,760 MB |

At 127 opens the first option still uses less than the video. One more opening puts it over. Low usage can also mean visitors cannot find the control. Check how many people can answer the product question before celebrating a small transfer total.

## Reproduce the calculation

Download [budget.py](budget.py). Run it locally with Python 3.9 or later. Each option takes three whole numbers in order — visits with at least one opening, up-front kB on every visit and additional kB on a visit with an opening. The defaults reproduce the first two rows.

```sh
python3 budget.py
python3 budget.py --visits 1000 --viewer 128 160 3600 --video 300 140 1600
python3 budget.py --viewer 100 3760 0
```

Total transfer equals visits multiplied by up-front kB plus opening visits multiplied by extra kB. Each visit counts once, even with repeated taps. Use decimal units of 1,000 bytes per kB and 1,000 kB per MB. The [tests](test_budget.py) run with `python3 test_budget.py`.

## Measure the two experiences

1. Give both suppliers the same job. For example, show a buyer how a lamp's mounting plate sits against a wall. Use the same product, device and page.
2. On a fresh visit, record the bytes transferred for the media before touching it. Include its still image and any player code, model, textures or video segments that arrived early. Exclude assets common to both pages.
3. Do the task once. Record additional transferred bytes between opening and the agreed endpoint. For video this might be the moment the mounting plate is visible. Use the actual media segments transferred. For 3D include any extra texture downloads during rotation.
4. Repeat several times. Use representative values, then try high and low opening counts separately for each medium. With no usage data, label these as scenarios. Keep repeat visits with warm caches in a separate comparison.

## Decide what to build

Choose a fixed shot if the same angle answers the question for everyone. Try rotation if the buyer needs to see several clearances at their own pace. Ask a reviewer to complete the task on a phone, record the time to the first useful view and confirm what they can learn if the player fails. The calculator estimates media transfer only. It cannot measure rendering speed, memory, visual quality or sales.

For a technical review, bring one product and the two measured runs to [NGL Studio's WebGL development team](https://nglabstudio.com/webgl-development/?utm_source=github&utm_medium=referral&utm_campaign=studio_media_budget_20261221&utm_content=tap_to_load).
