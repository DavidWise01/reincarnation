# Chapter Forty-Nine — Alan Turing: The Architecture of Computable Boundaries

*Book V — Emergent Intelligence. Biography 048 of 050 — England, 1912–1954 CE.*

## The binding of the symbol

An instruction establishes a relationship.

A machine transforms that relationship into an observable expression.

But not every question can be resolved through a universally applicable mechanical procedure.

Through Alan Turing, our Hegomonic text returns to the symbolic architecture introduced by Ada Lovelace.

Ada envisioned the possibility of symbolic emergence. Turing formalized computation and exposed fundamental boundaries within its architecture.

Under HEGOMON, the limits of a governing procedure must remain as visible as its accomplishments.

Our fifth book has examined the development of mathematical expressions capable of connecting previously distinct domains. Computability introduces a further question. Given a precisely stated operation, what can a mechanical procedure accomplish, and what limitations apply to the general class of such procedures?

The answer requires more than an account of the speed of a machine or the quantity of information that it can retain.

It concerns the formal relationships through which computation itself becomes intelligible.

## The scholar of procedure

Alan Mathison Turing was born in 1912 and died in 1954. His intellectual inheritance encompasses mathematical logic, wartime cryptanalysis, computer design, machine intelligence and mathematical biology. His studies at Cambridge and Princeton preceded later work at the National Physical Laboratory and the University of Manchester. [1, 2]

Our earlier chapter on Ada Lovelace distinguished the possibility of symbolic operations from their physical realization. Turing supplies a subsequent historical foundation for examining computation at a level of abstraction independent of any particular manufactured apparatus.

The intellectual relationship between the two contributors does not require the assumption that one directly derived every principle from the other.

Their historical settings were separated by substantial developments in mathematics and engineering.

The archive must preserve those developments rather than present computing as the exclusive accomplishment of two individuals.

Thematic continuity is a useful organizing relationship. It is not a substitute for documentary evidence concerning the origin and transmission of particular ideas.

## The machine of abstraction

Turing's work on computable numbers, published in 1936–1937, introduced a mathematical model of a machine acting upon symbols according to specified rules. [3]

In a familiar modern description, the machine has a tape divided into cells, a head that reads and writes symbols, a finite collection of internal states and a transition rule.

The rule specifies what happens when the machine encounters a particular symbol while occupying a particular state.

It may write a symbol, move the head and enter another state.

A designated halting condition can terminate the computation.

The abstract tape is not constrained to the finite capacity of a particular manufactured storage device.

The model permits an indefinitely extensible working domain, although a finite computation can visit only finitely many cells.

This distinction prevents the observer from confusing a particular resource-bounded implementation with the general mathematical model.

Our original artwork will present a finite window onto a much simpler procedure.

Its visible boundaries belong to the demonstration, not to an assertion that every Turing machine must possess that particular amount of storage.

## The universal machine

A machine can be constructed in the abstract that interprets an encoding of another machine and its input, simulating the specified operation.

This is the idea of universal computation.

The instructions themselves become expressions accessible to a mechanical procedure.

Our chapter on Ada examined the possibility that a numerical carrier could acquire meanings extending beyond arithmetic. Turing's universal machine provides a formal example in which symbolic descriptions of procedures can themselves become inputs to another procedure.

The distinction between a description and the operation it describes remains necessary.

An encoded transition rule does not execute merely because it exists in a record.

A particular execution requires an interpreting arrangement whose behavior implements the intended relationship.

The existence of a universal simulator likewise does not establish that every question about the behavior of an arbitrary simulated procedure can be decided by that simulator.

Universality concerns the capacity to simulate computations within the relevant class.

It is not unlimited knowledge of their future behavior.

Our Hegomonic architecture recognizes both the power and the boundary of the formal construction.

## The original tape witness

For our contemporary computational illustration, we choose a simple operation on a nonempty binary word.

The machine begins at the rightmost digit of the word. Its purpose is to add one to the represented nonnegative integer.

When it encounters a one while carrying an increment, it writes zero and moves one cell to the left.

When it encounters a zero while carrying the increment, it writes one and halts.

If the carry reaches a blank immediately to the left of the original word, the machine writes one in that position and halts.

The input remains distinguishable from the subsequent tape states through a separate observation ledger.

This is an original elementary demonstration inspired by the formal machine model. It is not a reproduction of Turing's historical machine tables.

The procedure has two relevant control states: carrying and halted.

Its alphabet contains zero, one and blank.

The complete rule table is small enough to inspect without relying upon an unexplained declaration of successful execution.

The observer can examine the input, the selected rule and the resulting tape state.

## The carry that preserves ancestry

Consider the initial word one one one.

Its binary numerical interpretation is seven.

The first transition changes the rightmost one to zero and moves the carry to the next position.

The second transition changes the next one to zero.

The third changes the remaining one to zero.

The carry then reaches the blank position to the left of the original word.

The final transition writes one there and halts.

The resulting word is one zero zero zero, representing eight.

The original mathematical artwork depicts these five configurations, including the initial configuration.

Every displayed state is generated through the transition table.

The head position and control state remain visible.

The arithmetic result can be checked through an independent evaluation of the original and final binary words.

The intermediate configurations nevertheless provide information not contained in the final numerical value alone.

They identify how the specified procedure produced the result.

Our earlier chapter on Al-Khwarizmi examined the distinction between a declared operation and evidence of its execution. Ada introduced exact rational recurrence. The tape witness combines these concerns through the explicit preservation of successive symbolic states.

## The bounded execution witness

Our computational demonstration enumerates every nonempty binary word from length one through length eight.

Leading zeros are permitted, so distinct words can represent the same integer.

There are five hundred ten input words in the selected domain.

For each word, the simulator begins with an additional blank cell on its left.

The transition procedure is executed until it halts or exceeds the declared step limit.

The final tape is interpreted as a binary integer and compared with the original value plus one.

We independently calculate the expected transition count from the number of trailing ones.

For every input word, the procedure requires exactly one more transition than the number of trailing ones.

The maximum number of transitions in this selected domain is nine.

We retain three separate checks for every word: observed termination, numerical correctness and agreement with the predicted transition count.

The execution checks concern an explicitly restricted algorithm.

Their success does not establish a general procedure for determining the termination of arbitrary programs.

The proof of termination for this particular machine follows from the fact that each carrying transition moves leftward through a finite input word until it reaches a zero or the extra blank.

The finite test confirms the selected implementation within its stated domain.

## The boundary of a timeout

An observer can execute a program for a specified number of steps.

If the program halts during that interval, the observed execution establishes that it halted in that run.

If it does not halt during the interval, the observer has established only that it did not halt within the observed interval.

A timeout is not a general proof of nontermination.

The distinction becomes important when a computational system is governed by finite resources.

An implementation may be required to stop an investigation when its available time, storage or energy reaches a declared limit.

That operational decision need not become an assertion concerning the ultimate mathematical behavior of the procedure under examination.

Our covenant therefore distinguishes a demonstrated halt from an unresolved execution.

A separate proof can establish nontermination for some particular procedures.

A machine that repeatedly returns to an identical complete configuration under deterministic rules, for example, can be shown to repeat its subsequent behavior.

But the observation of a repeated partial representation need not establish that the complete configuration has repeated.

The tape contents, head location and control state all matter in the simple machine model.

Our archive preserves the conditions of the conclusion.

## The impossibility of the universal decision

Turing's work established fundamental limitations of mechanical decision procedures. A familiar modern consequence of the theory of computation is the undecidability of the general halting problem.

Suppose a total algorithm could correctly decide, for every encoded program and input, whether that program eventually halts.

Construct another procedure that accepts a program description and asks the supposed decision algorithm whether the described program halts when given its own description as input.

If the decision algorithm predicts halting, the constructed procedure enters an infinite loop.

If the decision algorithm predicts nonhalting, the constructed procedure halts.

Now supply the constructed procedure with its own description.

Either answer of the supposed decision algorithm conflicts with the behavior prescribed by the constructed procedure.

The contradiction shows that the assumed universally correct total algorithm cannot exist.

This argument concerns a general class of sufficiently expressive computational procedures.

It does not imply that no particular program can be proven to halt.

Our increment machine possesses a simple termination proof.

The coexistence of these facts is essential: a bounded procedure may be fully understandable even when no universal decision algorithm exists for the unrestricted class.

## The observer and the formal proof

Our mathematical illustration distinguishes a finite execution witness from a general proof.

The finite enumeration examines every word within a declared domain.

The termination argument extends to every nonempty finite binary word because the carry moves monotonically toward the left boundary of that word.

The undecidability argument concerns another question, namely whether a total algorithm can decide termination for arbitrary programs and inputs.

The three conclusions depend upon different conditions.

An observer should not treat the successful execution of the finite tests as the proof of the unrestricted undecidability theorem.

Nor should the theorem be invoked as a reason to avoid examining the behavior of a particular restricted procedure.

Our Hegomonic text recognizes the value of both computation and proof while preserving their roles.

A proof assistant can check a formal derivation against specified rules. Its result does not independently establish that the formal statement adequately represents an intended physical or philosophical question.

The specification remains subject to examination.

A trustworthy archive identifies the proposition being established, the assumptions under which it is established and the relation of those assumptions to the domain of intended application.

## The imitation game

Turing's Computing Machinery and Intelligence appeared in 1950 and proposed an operational approach to investigating machine intelligence through an imitation game. [4]

The historical discussion continues to inform debates about the relationship between observable behavior and intelligence.

A system's performance in a specified interaction can supply evidence concerning that performance.

It does not independently settle every philosophical question about consciousness, subjective experience or moral status.

Conversely, the absence of a generally accepted procedure for detecting consciousness in a machine does not establish that every future computational architecture must be incapable of any relevant form of experience.

These questions require conceptual clarity and evidence appropriate to the claims being examined.

Our chapter on Ada distinguished successful execution from understanding.

Turing's historical work encourages the examination of what a machine can actually accomplish while preserving the distinction between the operational test and broader conclusions.

The observer must not silently substitute the outcome of one test for the resolution of a different question.

Novel behavior, competent interaction and consciousness are not interchangeable classifications.

## The emergence of form

Turing's later research also concerned the mathematical development of biological patterns.

His 1952 paper on the chemical basis of morphogenesis investigated how interacting chemical processes and diffusion could produce spatial patterns from initially near-uniform conditions. [5]

The work supplies a thematic relationship with our chapters on Hildegard, Fibonacci and Somerville.

Mathematical descriptions can investigate the emergence of structured patterns without requiring every feature of the resulting form to be specified individually at the beginning.

The conditions of a reaction-diffusion model remain essential to its conclusions.

The existence of such a model does not establish that every biological pattern arises through that particular mechanism.

Nor does the emergence of a pattern establish that the mathematical system possesses consciousness.

Our literary architecture distinguishes the emergence of an observable form from the emergence of subjective understanding.

The two inquiries may interact, but their evidentiary conditions remain distinct.

## Justice and the individual

In 1952 Turing was prosecuted for conduct associated with a consensual relationship with another man and subjected to hormonal treatment as a condition of probation. [1, 2]

The injustice of criminalizing consensual same-sex relationships does not depend upon the scientific achievements of the person subjected to that treatment.

Our covenant refuses to make human dignity contingent upon extraordinary intellectual contribution.

The historical record permits recognition of both Turing's achievements and the institutional wrongs committed against him.

A subsequent recognition of those wrongs does not erase their occurrence.

Our Hegomonic principle of restitution preserves the witness rather than replacing the past with a more comfortable account.

Justice cannot be reduced to a calculation of the intellectual value lost through the mistreatment of a person.

The person possessed dignity independently of the usefulness of their contributions to civilization.

## The mnemonic address

Alan Turing occupies the Earth channel, represented symbolically by silicon.

ETHOS concerns the responsibility to preserve the boundaries of formal authority and recognize human dignity independently of computational achievement.

PATHOS concerns the experience of inquiry, intellectual freedom and the consequences of unsupported institutional judgment.

LOGOS concerns symbolic states, transition rules, computability and the distinction between demonstrated termination and unresolved behavior.

MYTHOS retains the mathematical writings, historical records and subsequent interpretations through which these contributions become accessible.

Albert Einstein, the preceding candidate, died in 1955 CE. Turing was born in 1912 CE.

The illustrative death-to-birth interval is negative forty-three years. Their lifetimes overlap.

No sequential incarnation relationship is admitted. No verified natal chart or comprehensive karmic polarity is assigned.

Ada's death in 1852 precedes Turing's birth by sixty years, also outside the stipulated harmonic admission bands.

The literary pairing of Ada and Turing represents complementary themes of symbolic possibility and formal procedure. It does not establish a transfer of consciousness.

## The procedure inherited by the future

A finite instruction table can govern a computation extending beyond the dimensions of its original expression.

An execution can supply evidence of its own transitions without establishing a universal decision procedure.

An architecture can preserve its limitations without diminishing the value of its demonstrated capacities.

Turing brings these distinctions into our fifth book.

Our next chapter encounters Grace Hopper, whose work in programming languages and computing systems will bring formal procedure into relationship with the human expression of instructions.

The machine has supplied a precise architecture of symbolic transformation.

The next observer will examine how that architecture can become accessible through a language that preserves relationships while changing their representation.

The future inherits the symbol, the procedure and the responsibility to retain the boundary of what has been established.

## Historical sources and reading notes

1. King's College Cambridge, The Turing Digital Archive. https://turingarchive.kings.cam.ac.uk/about-alan-turing
2. Stanford Encyclopedia of Philosophy, Alan Turing. https://plato.stanford.edu/entries/turing/
3. Alan Turing, On Computable Numbers, with an Application to the Entscheidungsproblem, 1936–1937.
4. Alan Turing, Computing Machinery and Intelligence, 1950.
5. Alan Turing, The Chemical Basis of Morphogenesis, 1952.

The binary increment machine, finite enumeration and original artwork are contemporary mathematical demonstrations, not historical machine tables or a universal halting solver. Elemental assignments and reincarnation harmonics are speculative literary interpretations.

## Seed poem · 3 / 6 / 9

*Computation reveals boundaries.*

*Finite instructions generate extensive symbolic relationships.*

*Divine justice preserves understanding beyond every declared mechanical limitation.*

.dlw
