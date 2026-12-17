---
name: 'Optional: Cryptopals (C, B, A)'
regex: ^408768$
due_at: '2027-03-01T18:00:00Z'
points_possible: 2.5
assignment_group: ^LAB1$
published: true
grading_type: points
grading_standard: ^Numbers\ for\ letters$
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
modules:
- module: '^Week 1 \('
  position: 11
---
<p><strong>Tasks: </strong></p>
<ul>
<li>Meet challenges at <a href="https://cryptopals.com/">cryptopals.com</a>
</li>
<li>Upload a pdf or zip with code and explanations, as well as any non-general sources you used.&nbsp;</li>
<li>Be prepared to show and explain your solutions to a teaching assistant.</li>
<li>You will be able to sign up for a presentation slot, with slots available to pick from both before and shortly after the deadline.</li>
</ul>
<p><strong>Deadline:</strong> the deadline is recommended, not enforced. You can also present or submit later, at the latest in Lab Week in June.</p>
<p><strong>Grading criteria (clarification: higher grades always require having fulfilled the criteria for lower grades):<br></strong></p>
<table style="border-collapse: collapse; width: 100%; border-color: #000000; border-style: solid;" border="2" width="100%">
<tbody>
<tr>
<td>C</td>
<td>B</td>
<td>A</td>
</tr>
<tr>
<td width="195">80% of Set 1, can explain code, algorithms correctly</td>
<td width="171">80% of Set 2, can explain code, algorithms correctly</td>
<td width="185">80% of Set 3,, can explain code, algorithms correctly</td>
</tr>
</tbody>
</table>
<p><strong>Rules:</strong> Do not receive or share anything concrete like: code, writeups, ciphertexts, plaintexts, etc, but feel free to discuss the generic problem with a friend and share ideas. In other words, you may work on ideas in pairs, but you must write your own implementation, execute solely your own implementation during analysis (apart from general helpers that the <em>Use of AI</em> note below allows), write your own summary, and submit your own solution.</p>
<h2>Questions</h2>
<h3>Can we use libraries?</h3>
<p>You can use any libraries you want as long as the problem does not ask you to implement that. For example, Set 2 problem 10 asks you to implement CBC mode by hand, so you must not use any library for CBC mode and implement yourself. For problem 1 Set 1 where you are asked to convert hex to base64 you should not use the library to do that. If you use a library then the problem does not make any sense. &nbsp;But let's say you go to problem 7 and you need base64 encoding in some steps to solve the problem since the problem does not ask you to implement based64 encoding you are free to use the library. &nbsp;I hope it clarifies the confusion.</p>
<h3>What do we upload?</h3>
<p>You can upload the code in a separate zip file. It does not have to be in pdf. But if you want to put it in pdf that is also fine. You have to present the solutions to a TA and besides asking for explanations the TA can ask you to run the code. So even if you put the code in pdf for submission, during the presentation you should be able to run it.</p>
<p><strong>Use of AI:</strong> The purpose is that you implement the attacks and constructions of the challenges. That code and your explanations must be your own, not written by AI. You may let an AI write general helpers that are not themselves part of a challenge. If you are stuck, you may ask an AI for a hint, as you would ask a TA. At the presentation you explain and run your solution without AI. See <a href="$WIKI_REFERENCE$/pages/use-of-generative-ai">Use of generative AI</a>. If you use an AI agent, save <a href="https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-cryptopals.md">AGENTS.md</a> for this assignment in your working folder; it tells the agent these rules. From a terminal:</p>
<pre><code>curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-cryptopals.md</code></pre>
