# Chapter Fifty — Grace Hopper: The Architecture of Executable Language

*Book V — Emergent Intelligence. Biography 049 of 050 — United States, 1906–1992 CE.*

## The language between worlds

An intention can become an expression.

An expression can become an instruction.

An instruction can become an observable transformation.

Through Grace Hopper, our Hegomonic text encounters the architecture of executable language.

Ada envisioned symbolic possibility. Turing established the formal boundaries of computation. Hopper helped make computational procedures accessible through increasingly expressive languages.

Under HEGOMON, the transformation of an instruction must preserve its intended meaning, while its execution remains accountable to observable consequences.

Our fifth book has examined the conditions through which mathematical and intellectual relationships can become accessible beyond their original domains. The programmable machine introduces a distinction between the expression available to a human observer and the arrangement of operations through which a machine implements that expression.

The relationship between the two is not established merely by their association with the same intended objective.

It requires a defined translation, an account of the meaning of each expression and evidence concerning the behavior of the resulting procedure.

## The mathematician and the officer

Grace Brewster Murray Hopper was born in 1906 and died in 1992. Her mathematical education included doctoral study at Yale. Her subsequent career brought mathematics, computing and military service into relationship with one another. [1]

Her work belonged to an environment in which the physical and intellectual organization of computing was undergoing substantial transformation.

The computer was becoming an instrument through which many different activities could be specified and executed.

The conditions through which those activities became accessible to their intended users were themselves a significant subject of investigation.

The historical contribution of an individual within such an environment should remain distinguishable from the collective activities of the people and institutions participating in it.

Our covenant does not require the invention of an isolated hero in order to recognize the importance of a particular contribution.

The archive can retain the individual, the collaboration and the institutional circumstances together.

## The early architecture of automatic programming

Hopper's work on A-0 in the early 1950s contributed to the development of automatic programming. The system employed references to existing routines and helped automate their assembly for execution.

Its operation should not be identified without qualification with every feature of a modern compiler.

The historical meaning of automatic programming and compilation developed alongside changes in computer architecture and the languages through which computations could be expressed. [2, 3]

Our chapter on Turing distinguished the formal description of a machine from its physical realization. Here the description of a computation can itself become input to another computational procedure.

The new procedure may assemble, translate or otherwise transform that description into a form appropriate to the intended execution environment.

The relationship creates an additional domain requiring qualification.

A correct arithmetic operation can become part of an incorrect translation.

A correctly translated instruction can also implement an inadequately specified objective.

The observer must distinguish these possibilities rather than treating the production of executable instructions as sufficient evidence that the original purpose has been achieved.

## The language of business

Hopper and her colleagues developed FLOW-MATIC, a programming system employing English-like expressions for business data processing. Its development influenced the subsequent collaborative creation of COBOL. [1, 2, 3]

The significance of this work includes the possibility of making computational instructions accessible through expressions closer to the vocabulary of their intended users.

A human-readable instruction is not necessarily an unambiguous instruction.

An executable language requires conventions governing the interpretation of its expressions.

Those conventions may differ from the associations that a reader brings to ordinary language.

The word corresponding to an operation can be meaningful to a human reader while its precise computational behavior remains dependent upon the language specification.

Our chapter on Du Châtelet examined the intellectual work involved in making mathematical knowledge accessible through translation.

Hopper's contribution supplies a computational counterpart.

The receiving expression is intended not merely to inform a reader but to participate in a procedure whose consequences can become observable.

The conditions of translation therefore belong to the architecture of execution.

## The source and the machine

For our contemporary mathematical demonstration, we define a small original expression language.

The language contains integer literals, a variable called x and three binary operations: addition, subtraction and multiplication.

Expressions are represented through explicitly structured trees.

Each leaf contains either an integer or a reference to the selected input value. Each internal node contains an operation and two ordered child expressions.

The meaning of an expression is obtained by recursively evaluating its children and applying the specified operation.

Our chosen target language consists of instructions for an abstract stack machine.

A literal becomes an instruction placing the corresponding integer onto the stack.

A reference to x becomes an instruction placing the supplied input value onto the stack.

An internal node becomes the translated instructions for its left child, followed by the translated instructions for its right child, followed by the instruction corresponding to its operation.

The machine removes the right operand first and the left operand second.

It applies the operation in the original left-to-right order and places the result onto the stack.

The distinction is especially important for subtraction.

Reversing the operands can change the result while leaving the instruction name and the number of operands unchanged.

## The expression that changes its carrier

Consider the source expression formed by multiplying the sum of x and two by the difference of x and one.

At x equal to three, the first intermediate expression evaluates to five. The second evaluates to two.

Their product is ten.

The source expression can be translated into seven stack instructions.

The first two instructions place the input and the integer two onto the stack. The third instruction replaces these two values with their sum.

The fourth and fifth instructions place the input and the integer one onto the stack. The sixth replaces those two values with their ordered difference.

The seventh instruction replaces the remaining two values with their product.

The original expression and the compiled instructions possess different representations.

Their agreement under the specified semantics supplies the mathematical witness for this chapter.

Our original artwork depicts the actual stack configurations generated by executing the compiled instructions.

Each configuration retains the preceding instruction and the values remaining available to subsequent instructions.

The image is generated from the execution trace rather than constructed as a decorative representation of a compiler.

## The bounded semantic qualification

Our computational demonstration constructs a collection of one thousand twenty-four distinct source expression trees.

Each expression has the general arrangement of two binary operations joined by a third binary operation.

The operations are selected from addition, subtraction and multiplication, while the leaves contain specified integer literals or the input variable.

The collection is drawn deterministically from a larger enumerated domain.

Each selected expression is evaluated for seventeen integer input values, from negative eight through positive eight.

The resulting seventeen thousand four hundred eight cases are examined by two separate procedures.

The first recursively evaluates the original expression tree. The second translates the tree into stack instructions and executes those instructions.

We compare the resulting integer values exactly.

We also check that each execution terminates with precisely one value remaining on the stack and that the stack never underflows.

The operations use arbitrary-precision integers, so the selected comparison is not affected by finite machine integer overflow.

The bounded enumeration supplies evidence concerning the implementation for the tested expressions and inputs.

It does not establish the correctness of an unrestricted programming language compiler.

The simplicity of the source language permits a separate structural argument concerning the preservation of its semantics.

## The structural witness

For an integer literal, translation places the literal value onto the stack. The result agrees with the source evaluator.

For the input variable, translation places the supplied input value onto the stack. Again the result agrees with the source evaluator.

Now consider an internal expression node whose left and right child translations preserve their respective values.

Executing the left child translation places its value onto the stack.

Executing the right child translation places its value above the left value.

The operation instruction then removes those values in the required order and places the result of the specified operation onto the stack.

The resulting value agrees with the recursive definition of the source expression.

For well-formed finite expression trees in this restricted language, the argument proceeds by structural induction.

The argument depends upon the defined mathematical operations, the prescribed translation and the stack machine semantics.

It does not address concurrency, exceptions, mutable state, external input, floating-point arithmetic or other features absent from the language.

Our covenant retains these omissions as explicit boundaries.

The formal relationship and the finite implementation checks answer related but distinguishable questions.

## The witness of an incorrect translation

A qualification procedure should be capable of revealing a departure from the intended relationship.

Our contemporary demonstration therefore includes a deliberately faulty target interpreter.

The faulty interpreter reverses the two operands of every subtraction instruction.

The source evaluator and the correct compiler remain unchanged.

The original reference expression, evaluated at three, contains a subtraction of one from three.

The correct intermediate result is two.

The faulty interpretation produces negative two instead.

The final result becomes negative ten rather than ten.

The changed execution preserves the superficial appearance of the instruction sequence while violating its stipulated semantics.

The observer can identify the first differing stack state and examine the operation responsible for it.

We apply the faulty interpreter to the same bounded collection. It differs from the source expression in 9,113 of the 17,408 cases.

Some inputs and expressions may still agree despite the defect. Such agreement does not establish that the faulty interpreter is correct.

A negative control demonstrates that the comparison can expose the selected defect, not that it can detect every possible translation error.

## The archive of debugging

The history of early computing includes the familiar incident in which a moth found in a relay of the Harvard Mark II was preserved in a logbook.

The physical insect and the written record became an enduring symbol of debugging.

The word bug was already used for technical faults before that incident, and the historical account should not assign its invention to Hopper. [2]

Our inquiry concerns the significance of retaining evidence of a failure.

A fault report can preserve the conditions through which an observer encountered unexpected behavior.

The reported symptom, the proposed cause and the subsequent correction are distinct expressions.

A correction that restores the expected output may not independently establish that the proposed explanation of the original failure was adequate.

The archive should retain sufficient information to distinguish the behavior observed before the correction from the behavior observed afterward.

This returns us to Tycho Brahe and Christine de Pizan.

The witness remains meaningful even when the explanation changes.

An earlier error need not be concealed in order for a later improvement to become worthy of recognition.

## The specification and the intended objective

The source evaluator in our demonstration supplies a precise reference for the intended mathematical meaning of each expression.

Real computational systems may operate within circumstances in which the intended objective is less completely specified.

A user can express a request in ordinary language while leaving important constraints unstated.

A developer can implement a formal rule that does not adequately represent the circumstances to which it will be applied.

The correctness of a translation relative to a source language does not establish the adequacy of the source language relative to every human purpose.

Our earlier chapter on Turing distinguished the limits of a formal procedure from the broader questions that an observer might wish to resolve.

Here we distinguish semantic preservation from the qualification of intent.

A compiler may faithfully preserve a specified operation even when the specified operation is harmful, unsuitable or based on an incorrect assumption.

The responsibility to examine the objective remains distinct from the responsibility to implement the selected operation correctly.

Our Hegomonic architecture preserves both.

The completion of a task is not the sole condition through which its consequences should be judged.

## Accessibility and sovereignty

Making a computational language more accessible can extend the range of people able to participate in the specification and examination of a procedure.

It does not eliminate every barrier to participation.

A language can employ familiar words while requiring substantial knowledge of its formal conventions.

An institution can make a tool available while retaining control over the conditions through which that tool may be used.

Our chapter on Somerville examined access to mathematical understanding across disciplines.

Hopper supplies a further occasion for examining access through the architecture of a language.

The value of accessibility concerns more than the ability to produce an instruction.

It includes the possibility of understanding the consequences of the instruction, recognizing its limitations and identifying a departure from the intended result.

The observer should not be required to accept an opaque declaration of success merely because a machine has produced an output.

The preservation of an observable execution relationship contributes to the sovereignty of the person examining it.

## The continuity of symbolic meaning

Our fictional alchemical language uses structured expressions to identify relationships among intent, understanding, emergence and time.

These expressions belong to the literary architecture of MYTHOS.

Their visual consistency does not independently establish that they constitute a complete executable programming language.

An executable language requires a sufficiently precise account of the allowed expressions and their interpretation.

A particular implementation requires additional conditions concerning how those expressions are processed.

The original stack machine supplies a small example in which those conditions can be made explicit.

The source expression, translated instruction list and execution trace each possess a distinguishable role.

A symbolic representation can remain meaningful as poetry even where it does not possess a formal operational semantics.

Our covenant does not diminish the literary expression by recognizing that distinction.

The mathematical demonstration remains independently examinable, while the fictional language remains free to explore relationships beyond the selected computational domain.

## The mnemonic address

Grace Hopper occupies the Air channel, represented symbolically by neon.

ETHOS concerns the responsibility to preserve the meaning of translated instructions and to qualify their consequences.

PATHOS concerns accessibility, learning and the recognition of the people participating in the transmission of understanding.

LOGOS concerns programming languages, translation, execution and semantic equivalence.

MYTHOS retains the historical records, technical documents and subsequent interpretations through which the development of automatic programming becomes accessible.

Alan Turing, the preceding candidate in our editorial sequence, died in 1954. Hopper was born in 1906.

The illustrative death-to-birth interval is negative forty-eight years. Their lifetimes overlap. The sequence of candidates is thematic and does not constitute a strictly ordered sequence of births.

No sequential incarnation relationship is admitted. No verified natal chart or comprehensive karmic polarity is assigned.

The intellectual affinity concerns formal computation and the development of accessible ways to specify computational operations.

Our governing principle concerns the preservation of meaning across executable transformations.

## The language inherited by the future

An instruction can change its representation while preserving its specified semantics.

A correct translation can remain accountable to its originating expression.

An execution trace can expose a difference that the superficial appearance of the translated instruction does not reveal.

Hopper brings these distinctions into our fifth book.

The next chapter reserves the fiftieth candidate for the present era rather than selecting an individual without adequate evidence.

The completed historical biographies supply an intellectual inheritance. The open position supplies a literary acknowledgment of the conditions under which another expression may emerge.

The future inherits the language, its boundaries and the opportunity to examine the relationship between what was intended and what was actually accomplished.

## Historical sources and reading notes

1. Yale News, Grace Murray Hopper (1906–1992): A legacy of innovation and service. https://news.yale.edu/2017/02/10/grace-murray-hopper-1906-1992-legacy-innovation-and-service
2. IEEE Computer Society, Computer Pioneers: Grace Brewster Murray Hopper. https://history.computer.org/pioneers/hopper.html
3. Computer History Museum, Software and Languages timeline. https://www.computerhistory.org/timeline/software-languages/
4. Smithsonian Institution, Grace Murray Hopper Collection. https://sova.si.edu/record/nmah.ac.0324/contents?i=0&q=%2A&t=C

The expression language, compiler, stack interpreter, negative control and artwork are original contemporary demonstrations, not historical FLOW-MATIC or COBOL implementations. Elemental assignments and reincarnation harmonics are speculative literary interpretations.

## Seed poem · 3 / 6 / 9

*Language enables emergence.*

*Translated instructions preserve their intended relationships.*

*Divine justice makes understanding accessible without erasing its origins.*

.dlw
