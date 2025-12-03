# Basic CUI Design Principles

Conversational User Interface

- Key conversational design principles you need to implement in your chatbot
  - Prompt design
  - Context tracking
  - Personalisation
  - Error handling
  - Confirmation
  - Discoverability (pt 1)

---

- Prompt design

---

# Conversational design

## Conversational markers

- Timelines
  - (“First”, “Halfway there” and “Finally”)
- Acknowledgments
  - (“Thanks,” “Got it,” “Alright,” and “Sorry about that”)
- Positive feedback
  - (“Good job,” and “Nice to hear that”)
- Greetings
  - (Hi, Hello, Bye etc.)

BUT this may raise concerns of trying to be too human, needs to fit CUI person, because:

- unrealistic expectations
- uncanny valley effects
  - i.e. robot ok, stuffed animal good, zombie bad, healthy person great

Suggests that good design includes taking context from previous rounds.

- Context tracking
  - for each unknown, imagine as a latest implied value.
    - e.g. Bob ate lettuce. Joe ate Liz Truss. What did he eat? (= Joe, not Bob)
- Let the user decide how long the conversation should be
  - no absolute forced paths
  - try and infer if they want a short or long answer
- Set user expectations appropriately with comms
- Personalise the response with name, timezone or location
- Provide clear actionable prompts
  - e.g. "Do you want to send it or change it?"
- Be concise (in general)
- Help the user understand what they can do
- Help the user recover from errors

# Design process and tools

Basically build a flowchart of states.

These examples seem to use aliases for categories of clustering - e.g. "flight" to represent the
category of equivalence (e.g. of requesting a flight).

# Confirmations

Make confirming actions good.

# Error handling

'I’m sorry, I didn’t understand'

Can be irritating so see if more elegant ways exist.

Avoid guessing where multiple answers are available. a.k.a. Homonym resolution for disambiguation

Don't blame the user.

Design for both novices and experts.
