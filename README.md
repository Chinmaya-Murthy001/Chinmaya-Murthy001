<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Chinmaya! An ink drawing of a ferryman crossing rough water on a raft.">
</p>

<p align="center">
  <a href="https://github.com/Chinmaya-Murthy001/Sidekick/blob/main/docs/EVALUATION.md"><img src="assets/badges/stat-evals.svg" alt="Agent evals: 16 of 16"></a>
  <a href="https://github.com/Chinmaya-Murthy001/Raft-KV-Store"><img src="assets/badges/stat-raft.svg" alt="Raft nodes: 3"></a>
  <a href="https://github.com/Chinmaya-Murthy001/Band-Depth-on-Heat-related-environmental-conditions-"><img src="assets/badges/stat-solar.svg" alt="Years of sun data: 27"></a>
</p>

<h2 align="center">Know About Me</h2>

<img src="assets/daruma.svg" align="left" width="200" alt="A daruma doll with one eye painted in">

### Hey there! I'm Chinmaya

I study computer science at UMass Boston, and I like software that has to survive something: a crashed leader, a double-booked Thursday, a sensor having a strange day.

I wrote Raft in Go to find out what happens when a server dies mid-sentence. I built a meeting agent that books the call before anyone says "I'll send an invite". I also wrote an extension that tells me to go to bed after midnight. It has tests. It does not have authority.

<br clear="all">

<sub>The doll is a daruma. You paint one eye when you set a goal and the other when you reach it. Mine keeps finding new goals.</sub>

---

<img src="assets/headphones.svg" align="right" width="180" alt="Headphones with a live audio meter">

### Top Projects (built to survive bad days)

<a href="https://github.com/Chinmaya-Murthy001/Sidekick"><img src="assets/badges/sidekick.svg" align="center" alt="Sidekick"></a>
An AI agent that listens to a meeting and acts while people talk. It checks calendars, books the slot and assigns the tasks. It scored 12/16 on my first evaluation and **16/16** after I fixed the prompt and the grading, with a median of 2.8 s to act.

<a href="https://github.com/Chinmaya-Murthy001/Raft-KV-Store"><img src="assets/badges/raft.svg" align="center" alt="Raft KV Store"></a>
A replicated key-value store in Go with leader election, log replication, crash recovery and snapshots. I test it by killing the leader. The sample data is named after Luffy.

<a href="https://github.com/Pranathivutla30/Trace"><img src="assets/badges/trace.svg" align="center" alt="Trace"></a>
A Hackachusetts team build that finds the day a person's wearable data started to change. I built the first backend and the React dashboard. [Try it live](https://pranathivutla30.github.io/Trace/).

<a href="https://github.com/Chinmaya-Murthy001/arxiv-agent-lab"><img src="assets/badges/arxiv.svg" align="center" alt="arXiv Agent"></a>
A research assistant that searches arXiv, reads the PDFs and cites the page it got each claim from, because "trust me" is not a citation.

<a href="https://github.com/Chinmaya-Murthy001/Band-Depth-on-Heat-related-environmental-conditions-"><img src="assets/badges/solar.svg" align="center" alt="Solar Band Depth"></a>
27 years of Boston sunlight, ranked with functional band depth to find the most typical day and the strangest ones.

<br clear="all">

<h2 align="center">How My Database Survives a Murder</h2>

<p align="center">
  <img src="assets/raft-election.svg" width="100%" alt="Animation of a Raft election. n1 leads, then crashes. n2 stops hearing heartbeats, asks for votes, wins n3's vote and becomes leader. n1 returns as a follower and catches up.">
</p>

<p align="center"><sub>Raft leader election in 18 seconds. The <a href="https://github.com/Chinmaya-Murthy001/Raft-KV-Store/blob/main/raft/node.go">real one</a> is in Go.</sub></p>

<h2 align="center">Things I Learned the Hard Way</h2>

| Lesson | What taught me |
|---|---|
| **Save it, then say it.** If a node answers before it writes to disk, a crash turns that answer into a lie. | Raft KV Store |
| **Put guardrails in code, not in the prompt.** My agent can't approve its own emails to outsiders, however nicely it is asked. | Sidekick |
| **Read the failures before you fix the model.** One of my agent's "wrong" answers was right, and the test was wrong. | Sidekick |
| **Crash safety needs a real crash.** Kill the process, restart it, then check the data. | Raft KV Store |
| **The average day may never have happened.** A functional median picks a real day from the data. | Solar Band Depth |

<h2 align="center">Toolbox</h2>

<p align="center">
  <img src="assets/badges/tool-python.svg" alt="Python">
  <img src="assets/badges/tool-go.svg" alt="Go">
  <img src="assets/badges/tool-javascript.svg" alt="JavaScript">
  <img src="assets/badges/tool-fastapi.svg" alt="FastAPI">
  <img src="assets/badges/tool-react.svg" alt="React">
  <img src="assets/badges/tool-vite.svg" alt="Vite">
  <img src="assets/badges/tool-claude.svg" alt="Claude API">
  <img src="assets/badges/tool-huggingface.svg" alt="Hugging Face">
  <img src="assets/badges/tool-gradio.svg" alt="Gradio">
  <img src="assets/badges/tool-sqlite.svg" alt="SQLite">
  <img src="assets/badges/tool-pandas.svg" alt="pandas">
  <img src="assets/badges/tool-numpy.svg" alt="NumPy">
  <img src="assets/badges/tool-pytest.svg" alt="pytest">
</p>

<h2 align="center">Connect</h2>

<p align="center">
  <a href="https://github.com/Chinmaya-Murthy001"><img src="assets/badges/github.svg" alt="GitHub"></a>
  <a href="https://github.com/Chinmaya-Murthy001?tab=repositories"><img src="assets/badges/repos.svg" alt="All repositories"></a>
  <a href="https://pranathivutla30.github.io/Trace/"><img src="assets/badges/demo.svg" alt="Trace live demo"></a>
</p>

> Every distributed system is a group project. Raft is what happens when the group agrees on who is doing the work.

<h2 align="center">Contribution</h2>

<p align="center">
  <img src="assets/contributions.svg" width="100%" alt="Monthly contribution graph for the last 12 months">
</p>
