<!-- Header -->
<p align="center">
    <img src="https://capsule-render.vercel.app/api?type=waving&color=timeGradient&height=300&&section=header&text=Hi%20There&fontSize=90&fontAlign=50&fontAlignY=30&desc=I'm%20Yantao%20Yu&descAlign=50&descSize=30&descAlignY=60&animation=twinkling"/>
</p>

<!-- Welcome -->
<p align="center">
    <img src="https://readme-typing-svg.demolab.com?font=Orbitron&size=25&pause=1000&center=true&vCenter=true&random=false&width=600&lines=Welcome+to+my+GitHub+profile+page+!"/>
</p>

<!-- Contribution -->
<!-- 
<p align="center">
    <img align="center" width="400" src="https://github-readme-stats.vercel.app/api?username=oatnayuy&theme=transparent&show_icons=true&hide_border=true&show=reviews&hide_title=true&hide=contribs" />
    <img align="center" width="400" src="https://streak-stats.demolab.com?user=oatnayuy&theme=transparent&date_format=%5BY.%5Dn.j&hide_border=true" />
</p>
 -->
 
<!-- Contribution Graph -->
<p align="center">
    <img width="800"
         src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=oatnayuy&theme=github-compact&hide_border=true&area=true&custom_title=Contribution%20Graph"/>
</p>

<h3 align="center"><a href="https://yuyantao.com/">yuyantao.com</a></h3>

## Projects

<p>
  <strong><a href="https://github.com/oatnayuy/LUCA">LUCA</a></strong> &nbsp; <code>TypeScript</code><br />
  A runtime for conversational agents with isolated sessions, long-term memory, and resumable streams.
</p>

<p>
  <strong><a href="https://github.com/oatnayuy/ollama-gateway">Ollama Gateway</a></strong> &nbsp; <code>Go</code><br />
  A service that schedules inference requests across Ollama workers by model, priority, and GPU ownership.
</p>

## Open Source Contributions

<!-- contributions:start -->

<details open>
<summary><strong>Hindsight</strong> &nbsp; <code>4 issues</code></summary>

<br />

| Reference | [hindsightai/&#8203;hindsight](https://github.com/hindsightai/hindsight) |
| :--- | :--- |
| [Issue&nbsp;#7894](https://github.com/hindsightai/hindsight/issues/7894) | Delta page refresh advances the watermark past in-scope observations after all searches return zero hits |
| [Issue&nbsp;#7477](https://github.com/hindsightai/hindsight/issues/7477) | Reproduced a case where **incremental refresh** skipped a memory when two PostgreSQL transactions committed out of order. The maintainers [merged a fix](https://github.com/hindsightai/hindsight/pull/7566). |
| [Issue&nbsp;#7474](https://github.com/hindsightai/hindsight/issues/7474) | Traced incorrect topic grouping to **Chinese speaker labels** and shared a patch with regression tests. |
| [Issue&nbsp;#7478](https://github.com/hindsightai/hindsight/issues/7478) | Showed how one unrelated observation moved 118 existing memories between files and proposed grouping them by **event or goal**. |

</details>

<details>
<summary><strong>Honcho</strong> &nbsp; <code>1 patch</code></summary>

<br />

| Reference | [plastic-labs/&#8203;honcho](https://github.com/plastic-labs/honcho) |
| :--- | :--- |
| [Issue&nbsp;#1599](https://github.com/plastic-labs/honcho/issues/1599#issuecomment-7694522276) | Reproduced unstable results when **timestamps tied** at the query limit. Shared a [patch and regression test](https://github.com/oatnayuy/honcho/commit/428d1fdcb176b53084d51f8406a73a765ffc8548) that cover both queries and use the record ID to break ties. |

</details>

<details>
<summary><strong>Freefall</strong> &nbsp; <code>25 contributions</code></summary>

<br />

| Reference | [walidboulanouar/&#8203;freefall](https://github.com/walidboulanouar/freefall) |
| :--- | :--- |
| [Comment on&nbsp;#226](https://github.com/walidboulanouar/freefall/pull/226#issuecomment-7880671936) | fix(audio)&#58; retain short frames that make up the speech onset |
| [Issue&nbsp;#3387](https://github.com/walidboulanouar/freefall/issues/3387) | Local voice decider treats everyday English speech as commands and misses valid requests |
| [Issue&nbsp;#3117](https://github.com/walidboulanouar/freefall/issues/3117) | macOS onboarding leaves the on-screen practice button disabled after Stop during startup |
| [Issue&nbsp;#3116](https://github.com/walidboulanouar/freefall/issues/3116) | macOS Settings shows an empty Memory list after a user task is remembered |
| [Issue&nbsp;#3111](https://github.com/walidboulanouar/freefall/issues/3111) | Local voice decider skips “打開行事曆” and treats “显示器太亮了” as a request |
| [Issue&nbsp;#3082](https://github.com/walidboulanouar/freefall/issues/3082) | Stop or disconnect can leave early speech recognition running just after push-to-talk release |
| [Issue&nbsp;#3081](https://github.com/walidboulanouar/freefall/issues/3081) | Push to talk queues 停停停 or やめてやめて as a new task instead of stopping the running task |
| [Comment on&nbsp;#2858](https://github.com/walidboulanouar/freefall/pull/2858#issuecomment-7981944095) | Resume Mac voice playback after the audio engine stops |
| [Review&nbsp;#1924](https://github.com/walidboulanouar/freefall/pull/1924#pullrequestreview-6423924351) | Live&#58; wait for cancelled tool tasks during close before returning |
| [Review&nbsp;#1792](https://github.com/walidboulanouar/freefall/pull/1792#pullrequestreview-6423924615) | Live&#58; avoid double counting partial or replayed Gemini usage reports |
| [Review&nbsp;#1786](https://github.com/walidboulanouar/freefall/pull/1786#pullrequestreview-6423924490) | Live&#58; keep duplex tool replies when the user speaks before dispatch or during a send |
| [Comment on&nbsp;#988](https://github.com/walidboulanouar/freefall/pull/988#issuecomment-7880671675) | Support interruptible Doubao Seed voice turns in Live mode |
| [PR&nbsp;#1606](https://github.com/walidboulanouar/freefall/pull/1606) | Reproduced **missing screen crops** on retry while [reviewing PR #1077](https://github.com/walidboulanouar/freefall/pull/1077#pullrequestreview-6370629115). Proposed reusing crops only for the same frame. |
| [PR&nbsp;#998](https://github.com/walidboulanouar/freefall/pull/998) | Added a cancellation callback for **transcription requests** left running after a stop or disconnect. |
| [PR&nbsp;#1032](https://github.com/walidboulanouar/freefall/pull/1032) | Scoped the macOS task display to the **active session** so stale tasks stay hidden after reconnection. |
| [PR&nbsp;#1034](https://github.com/walidboulanouar/freefall/pull/1034) | Added support for repeated Chinese and Japanese **stop commands** in transcripts without spaces. |
| [PR&nbsp;#1616](https://github.com/walidboulanouar/freefall/pull/1616) | Added 26 test cases to distinguish **Chinese voice commands** from everyday speech in both simplified and traditional scripts. |
| [PR&nbsp;#1614](https://github.com/walidboulanouar/freefall/pull/1614) | Added a **retry path** for the macOS onboarding demo after an interrupted connection attempt. |
| [PR&nbsp;#1615](https://github.com/walidboulanouar/freefall/pull/1615) | Updated the macOS **memory list** to reflect new entries and deletions while Settings stays open. |
| [PR&nbsp;#1630](https://github.com/walidboulanouar/freefall/pull/1630) | [Reproduced missing MCP tasks](https://github.com/walidboulanouar/freefall/issues/163#issuecomment-7793827588) over stdio and HTTP and documented how to connect clients to a **custom port**. |
| [Issue&nbsp;#2333](https://github.com/walidboulanouar/freefall/issues/2333) | Showed how changing audio chunk boundaries made the voice detector count a **60 ms tone** as 90 ms of speech. |
| [Comment on&nbsp;#2348](https://github.com/walidboulanouar/freefall/pull/2348#issuecomment-7863041574) | Traced **premature cutoffs** in quiet speech to a peak level left over from the previous recording. |
| [Review&nbsp;#1589](https://github.com/walidboulanouar/freefall/pull/1589#pullrequestreview-6383693415) | Found that a change in audio chunk size could drop **quiet speech** and [retested the fix](https://github.com/walidboulanouar/freefall/pull/1589#issuecomment-7861853847) with 30 ms and 40 ms chunks. |
| [Review&nbsp;#775](https://github.com/walidboulanouar/freefall/pull/775#discussion_r4945297618) | Suggested **synthetic frames** for a cancellation test and [verified that all 15 tests ran without screen capture](https://github.com/walidboulanouar/freefall/pull/775#discussion_r4986466829). |
| [Review&nbsp;#978](https://github.com/walidboulanouar/freefall/pull/978#pullrequestreview-6384755235) | Checked **38 examples** across three README translations and flagged hardware and microphone limitations. |

</details>

<details>
<summary><strong>ReMe</strong> &nbsp; <code>1 contribution</code></summary>

<br />

| Reference | [agentscope-ai/&#8203;ReMe](https://github.com/agentscope-ai/ReMe) |
| :--- | :--- |
| [Comment on&nbsp;#767](https://github.com/agentscope-ai/ReMe/issues/767#issuecomment-7980196779) | ReMe5 Preview — Proactive Runtime and Roadmap |

</details>

<!-- contributions:end -->
