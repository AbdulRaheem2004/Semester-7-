# EL2003 - Computer Organization and Assembly Language - Lab

**Section:** BAI-3A  
**Instructor on the course outline:** Hamad Ahmad  
**Exam weighting:** Lab tasks 15%, Sessional-I 35%, Final 50%.

> The ranking below is a study order, not a prediction of marks. The final contributes half of the course grade, so final-paper evidence is called out separately from the current Sessional-I paper.

## Classroom status and saved materials

The signed-in university profile `p230591@pwr.nu.edu.pk` lists COAL Lab AI 3A as an enrolled class. The class was available during review.

The course folder contains:

- Six teacher assignment sheets: `COAL_Lab_01 Task.docx`, `COAL_Lab_02 Task.docx`, `COAL_Lab_04 Task.docx`, `COAL_Lab_06 Task.docx`, `COAL_Lab_07 Task.docx`, and `COAL_Lab_08 Task.docx`.
- Nine distinct slide decks covering Labs 01-03, conditions, bitwise logic, shifts and rotation, stack, video memory, and interrupts. There are ten PowerPoint files because `conditions in assembly.pptx` is present in both Assignments and Slides.
- The course outline, saved twice: once in Assignments and once in Other Materials.

The Classroom list also has text-only Flag Register and Task 05 posts. The NASM post points to GitHub; it was not opened or downloaded because the requested source boundary is campus course content.

The outline and assignment sheets identify Hamad Ahmad. The Lab 08 task file's internal heading says LAB #07, so its filename and task content are used to distinguish it.

## What the course content covers

The outline sequence moves from IDE setup and first programs to direct and indirect addressing, flags, jumps, sorting, shifts and rotation, masking, subroutines, stack, and video-memory output.

The saved assignments add practice in register transfer and debugger tracing; immediate, direct, and indirect memory access; loops, conditions, and array processing; carry detection; shifts and bit masks; stack operations; and subroutines that find array values or count positive and negative numbers. The slides add conditions, logical operations, stack, video memory, and interrupts.

## Past-paper evidence

There are **3 confirmed lab paper sets**, counted as sets rather than image pages: two Finals and one Sessional 1. The Finals are Ahsina Zohra (2015) and Muhammad Yousaf (2018); the Sessional 1 is Saad Ahmad (2026).

The 2018 Final clearly asks for input of a string of at least 30 characters, separate vowel counts, and conversion of vowels to uppercase. The 2015 Final scan has substantial unreadable text; readable portions point to recursive character-frequency processing and an employee record structure with salary history. Treat those as evidence to practice, not a reliable frequency estimate.

The 2026 Sessional 1 asks for word-based memory operations and backups, arithmetic on a data balance, and an eight-word price array built and updated with loops without `MUL`. These are useful current-class signals, but they are Sessional-I evidence, not Final evidence.

None of these three paper-set teachers matches the supplied priority-teacher aliases. No teacher-specific adjustment is supported by the retained set.

<!-- pagebreak -->
## Exam-first study order

### 1. String processing and subroutines

Practice buffered input, traversing characters, counting each vowel, changing selected characters, and printing the result. Extend this to per-character frequency and a recursive procedure. This is the clearest readable Final task, from Muhammad Yousaf (2018).

### 2. Arrays, loops, and memory addressing

Build and update word arrays with a pointer that advances by the word size. Practice copying memory values through registers, backup arrays, counting or reversing array elements, and loop termination. The 2026 Sessional-I price-array task and the addressing/loop assignments support this priority.

### 3. Arithmetic, flags, and boundary cases

Work through balance calculations and multi-step sums, then detect carry or overflow when byte-sized values exceed their range. Predict flag changes and explain why the loop stops. The 2026 Sessional-I tasks and Lab 04 sheet cover these behaviors.

### 4. Structured data and recursive processing

Practice the readable 2015 Final themes: a character-frequency array using a recursive procedure, and an employee structure with salary history and a computed expected salary. The scan is incomplete, so confirm each solution against the readable wording in the compendium.

### 5. Bitwise operations, masks, shifts, and rotation

Use `AND`, `OR`, `XOR`, `TEST`, shifts, and rotations to inspect or change selected bits and to implement arithmetic where required. The course outline, Lab 06 and Lab 08 tasks, and related slides cover this material; the retained Final evidence is limited.

### 6. Stack, sorting, and output details

Trace `PUSH` and `POP`, stack-pointer changes, and subroutine calls and returns. Then revise sorting, video-memory output, interrupts, and the instructor's assembler/debugger workflow from the outline and slides. These are explicit course topics, but the retained Finals do not establish their relative mark share.

## Practice plan

- Write complete programs from a blank file; annotate registers, memory layout, loop bounds, and expected output before running them.
- For arrays, test lengths of one, even and odd lengths, boundary values, and repeated values.
- For strings, test uppercase and lowercase vowels, no vowels, repeated characters, and the minimum input length.
- Trace flags and stack contents instruction by instruction, then verify in the class toolchain.
- Use the Final question evidence first, then use Sessional-I and course materials to fill gaps. Because only one Final has a clearly readable programming prompt and the teacher list has no match in these sets, do not treat the ranking as a statistical forecast.

## Sources and limits

This guide uses the saved `COAL_Outline.docx`, the six assignment sheets and slide decks in this course folder, the three confirmed EL2003 paper sets, the local Question Compendium, and the Paper Set Count Report. The 2015 scan and several other question lines are unreadable or normalized from small text. The topic order combines the readable Finals with Sessional-I and syllabus coverage; it is qualitative, not predicted percentages.

## Latest paper review

Identified sets: **3**, including **2 finals**. The paper inventory and topic charts were rebuilt across all six courses. No additional identified set was added to this course in the latest PPIT search; the priorities above remain based on its existing course materials and archived papers. OCR and topic assignments remain approximate.

See the updated Question Compendium and Topic Share by Teacher report in the root reports folder. Final weighting remains 50% for this study plan; older course outlines may differ.
