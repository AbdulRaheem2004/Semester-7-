# Software Design and Analysis: scanned paper text

Machine-generated OCR, organized by scan. OCR can misread symbols, handwriting, names and question numbers; consult the linked source images. Duplicate scans are included.

## Final M. Taimoor Khan 2022 Page 01.jpg

Source: [sem7/Software Design and Analysis/M. Taimoor Khan/Finals/Final M. Taimoor Khan 2022 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2001.jpg)

```text
a

National University (@)

Peshawar Campus

) l of Computer & Emerging Soe KO
wma

Student Name: Roll No:
Program: BS(CS) / BS (SE) Examinati
Semester: Spring-2022 CERAe te
ee ene es = Marks: 110 Weightage: 50
Course: OOAD / SD & Analysis / SD & Architecture ; ate: 23" June 2022

Nstructor Name: M. Taimoor Khan

NOTE: Attempt all questions.

Question 1: Explain the following in no more than three sentences [30 Marks]
eS. arks

& Agile manifesto.
ob. Role of UML in OOAD.

C. Differentiate between integration testing and acceptance testi
os ifferentiate between milestone and artifact. we
ia a ae is captured by operation contracts,

jate between strict and relaxed layered architecture.
{Question 2 Answer dae ollowiia about software process models. (20 Marks]
erative and an incremental process model, which one is better and why.
|

on Specific type of applications suit the build and fix model better.
v Mento ae in Rational Unified Process modél as compared to other agile process models.
Bocas n at least two advantages of maintaining a traceability matrix during software development

Question 3: Answer the following about GRASP patterns. {20 Marks]

A. What would be the impact of creator patterns on cohesion and coupling.
yan is information expert in assigning responsibilities.

Sly Ste between centralized and decentralized controller.
w& What is the role of Utility or technical layer classes.

Wonestion 4: Identify sections of the detailed use case to which each of the following statement belongs.
a. The price cannot be calculated in rupees {10 Marks}
b. Users from Pakistan are considered
c. If price not mentioned email operator 4 pt?
d. Total price
e. Operator

on 5: Read the following description carefully and draw the following diagrams [30 Marks]
. arks

one or more as required)
grams (one or more as required)

ae

a. Use case diagrams (
b. System sequence dia
c. domain model

4

The ATM will service one customer at atime. A customer will be required to insert an ATM card
he 1 (PIN) - both of which will be sent to the baile for vali eee ae
part of eac

i identification 0 b m on
personal identi hen b
] then be able to perform one or more transacti ained in
ons. The card will b i
e retained i

i r wil
transacuion. he custome vey a
the machine wnt ne customer indiesiss that he/she desires no further transactions, at which point it will b
ol ae , it Wl e

returned.
```

## Final M. Taimoor Khan 2022 Page 02.jpg

Source: [sem7/Software Design and Analysis/M. Taimoor Khan/Finals/Final M. Taimoor Khan 2022 Page 02.jpg](../../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2002.jpg)

```text
eit

——

er must be

able
checks M an envelope. The eae
Verification when the envel 3

the bank before physically
3. A customer must beal

4. A customer must bea
A custome

accepting the envelope.

ble to make a transfer of money between any two accounts linked to the card.

ieee abe to make a balance inquiry of any account linked to the card.

a request from the machi 0 abort a transaction in progress by pressing the Cancel key instead of responding to

that it was allowed b ine. The ATM will communicate each transaction to the bank and obtain verification

heaven arse y the bank. Ordinarily, a transaction will be considered complete by the bank once it has
approy ed. In the case of a deposit, a second message will be sent to the bank indicating that the customer

has deposited the envelope. (If the customer fails to deposit the envelope within the timeout period, or presses

cancel instead, no second message will be sent to the bank and the deposit will not be credited to the

customer.) ;

If the bank determines that the customer's PIN is invelid

before a transaction can proceed. If the customer is un2!

card will be permanently retained by the machine, anc

back.

If a transaction iails for ar

omer will be required to re-enter the PIN
ssfully enter the PIN after three tries, the
stomer will have to contact the bank to get it

on other than an invalid PIN, the ATM will display an explanation of the
problem, and will hen ask the customer whether he/she wants ransaction.

The ATM vide the cust with a printed receipt for each successful transaction, showing the date,
time, m 2 lecation, type of transaction, account(s), amount, and ending and available balance(s) of the
affected account ("to" account for transfers).

The ATM will have a key-operated switch that will allow an operator to start and stop the servicing of
customers. After turning the switch to the "on" position, the operator will be required to verify and enter the
total cash on hand. The “machine can only be tumed off when it is not servicing a customer. When the switch
ed to the “off” position, the machine will shut down, so that the operator may remove deposit envelopes
blank receipts, etc. : i

ternal log of transactions to facilitate resolving ambiguities arising from a
hardware failure in the middle 0: a transaction. ae bie, ie in be ee aes ie ie aa
and shut down, for each message sent to the Bank (along with the respons | ,

d ing of cash, and for the receiving of an envelope. Log entries may contain card numbers and dollar
ispensin ,

amounts, but for security will never contain a 21.
5

d the machine with cash,
PM will also maintain an

Note: Bank is system actor for the ATM machivie

_-- END
```

## Facebook Sessional 1 Sameed Ur Rehman 2026 Page 01.jpg

Source: [sem7/Software Design and Analysis/Sameed Ur Rehman/Sessional 1 (S1)/Facebook Sessional 1 Sameed Ur Rehman 2026 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Sameed%20Ur%20Rehman/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Sameed%20Ur%20Rehman%202026%20Page%2001.jpg)

```text
rs
yeh dy
. . AN
F National University of Computer and Emerging Sciences apie

Peshawar Campus

Software Design and S-1 Exam Fall-26

: Total Time (Hrs): 1
Analysis (CS3004) Total Marks: 15
Date: 19-September-2026 Total Questions: 4
Course Instructor(s)
Mr. Samerd UrRehman

\

Roll No Section Student Signature

Do not write below this fine
Attempt all the questions.

CLO #1: Understand the role of design and its major activities within the software development
process,
Q1: State whether software wears out over time like pacdeare: ond explain what Actually causes
software to fail during its lifecycle, in your answer, nen my seas what causes the Sudden jumps
{spikes) in the software failure rate curve after maintenance, {marks 2.5)
Q2: Identify the main objective of the architectural design phase and how |
design phase. Also briefly describe how non-functional fequirement sy
influenced by Detailed design.

U differs from the detailed

ich as “maintainability” js
(marks 2.5}

CLO #2: Apply and use UML to develop an analysis Modet based on

Scenario: "GreenRide- Smart Compus Bike-Sharing System"

The university administration wants to launch GreenRide, a smart bike-sh;

faculty across campus. The system works as follows:

@ Aregistered rider opens the GreenRide mobile app, locates the
and scans a QR code on a bike to unlock it. The bike's loT lock communicates wirelessly with
the central server to verify the rider’s account status before releasing the lock.

@ Once uniocked, the ride timer starts, The rider can pause a ride at any docking station without
ending it, or end the ride entirely by docking the bike at any station and confirming on the app

@ Whenaride ends, the system calculates the fare based on distance and duration, and attempts
to auto-deduct the amount from the rider's GreenRide wallet. If the wallet balance is
insufficient, the app prompts the rider to top up before the bike lock iS permitted to fully re-

engage.
@ A campus administrator monitors bike station capacity, flags blkes for maintenance when
tiders report a fault, and can adjust pricing dynamically Curing peak class-change hours.

@ Amaintenance technician receives flagged bikes, inspects them, and marks them either back
in service or removed from the fleet.

requirement $P&Cifications
ating pilot for students and

Nearest bike station on a Map,

This is a pilot project: the university wants the system lau:
hard deadline), but it also expects requirements to change significantly once real usage data comesin

particularly around pricing logic and loT lock reliability, which the team has never Integrated with
before and considers the single biggest technical risk on the project.

inched before the start of next semester {a

Fall 2026 Department of Computer Science Page 1 of 2
```

## Facebook Sessional 1 Sameed Ur Rehman 2026 Page 02.jpg

Source: [sem7/Software Design and Analysis/Sameed Ur Rehman/Sessional 1 (S1)/Facebook Sessional 1 Sameed Ur Rehman 2026 Page 02.jpg](../../sem7/Software%20Design%20and%20Analysis/Sameed%20Ur%20Rehman/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Sameed%20Ur%20Rehman%202026%20Page%2002.jpg)

```text
National University of Computer and Emerging Sciences
Peshawar Campus

Q3: Consider the actors Rider, Campus Administrator, Maintenance Technician, and the System itself
(which auto-verifies account status and calculates fares).

Draw a Use Case Diagram for GreenRide. Your diagram must include: all four actors listed above; at
least 8 use cases(processes} drawn from the scenario; ONE <cinglude>> relationship; and ONE
<coxtend>> relationship (clearly justify, in one sentence next to the relationship, why you modeled it

as include vs. extend). {marks 04}

odel based on requirement specifications
“Unlock Bike” process, showing the Rider
xternal entities/processes and the data

signal). Then decompose it into a
[marks 03)

CLO #2: Apply and use UML to develop an anolysis m
Qé4: (a) Oraw a Context-Level DFO (Level Of DFD-0) for the
and the central server's account-verification component as C3
flows between them (6.24 QR scan data, account status, unlock
Level-1 OFD showing at least 3 Internal processes:

ITH SWIMLANES (one lane each for Rider and System) for the “End
055, Your disgram must include: a decision node tor “Is wallet balance

balance & insufficient ‘and correct notations,
{marks 03}

(b) Drow an Activity Diagram V/I
Ride and Auto-Deduct Fare” proc
sufficient?™; the alternative top-up path when

Fall 2026 Department of Computer Science Page 2 of 2
```

## Sessional 1 (S1) Sameed Ur Rehman 2026 Page 01.jpg

Source: [sem7/Software Design and Analysis/Sameed Ur Rehman/Sessional 1 (S1)/Sessional 1 (S1) Sameed Ur Rehman 2026 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Sameed%20Ur%20Rehman/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Sameed%20Ur%20Rehman%202026%20Page%2001.jpg)

```text
National University of Computer and Emerging Sciences }
Peshawar Campus

Software Design and S-1 Exam Fall-26
Analysis (CS3004) Sota Time (Hea):

1
Total Marks: 15
Date: 19-September-2026 Total Questions: 4
Course Instructor(s)
Mr. Sameed Ur Rehman
\
Roll No Section Student Signature
Do not write below this line
Attempt all the questions.
CLO #1: Understand the role of design and its major activities within the software development
process,
‘Qh: State whether software wears out overtime Ike hardware, and explain what achualy/Goasey—
software to fail during its lifecycle. In your answer, briefly describe what causes the sudden jumps
(spikes) in the software failure rate curve after maintenance. Imarks 25]

Q2: Identify the main objective of the architectural aan phase and how it differs from the detailed
design phase. Also briefly describe how non-functional requirement such as “maintainability” is
influenced by Detailed design. limarks -
CLO #2: Apply and use UML to develop an snalysis Model based on requirement Specifications
The university administration wants to launch GreenRide, a smart bike-sharing pilot for students and
faculty across campus. The system works as follows:

© Aregistered rider opens the GreenRide mobile app, locates the nearest bike station on a map

and scans a QR code on a bike to unlock it. The bik: »

i e's loT lock communicates wirelessly with
the central server to verify the rider's account statu:

s before releasing the lock.
Once unlocked, the ride timer starts. The rider can Pause a ride at an

'y docking station without
ending it, or end the ride entirely by docking the bike at any station and confirming on the app.
When a ride ends, the system calculates the fare based on distance and duration, and attempts
to auto-deduct the amount from the rider's GreenRide wallet. If the wallet balance is
insufficient, the app prompts the rider to top up before the bike lock is Permitted to fully re-
engage.

A campus administrator monitors bike station Capacity, flags bikes for maintenance when
riders report a fault, and can adjust Pricing dynamically during peak class-change hours.

A maintenance technician receives flagged bikes, inspects them, and marks them either back
in service or removed from the fleet.

This is a pilot project: the university wants the system launched before the start of next semester (a
hard deadline), but it also expects requirements to change significantly once real usage data comes in
particularly around pricing logic and loT lock reliability, which the team has never integrated with
before and considers the single biggest technical risk on the project.

Fall 2026 Department of Computer Science Page 1 of 2
```

## Sessional 1 (S1) Sameed Ur Rehman 2026 Page 02.jpg

Source: [sem7/Software Design and Analysis/Sameed Ur Rehman/Sessional 1 (S1)/Sessional 1 (S1) Sameed Ur Rehman 2026 Page 02.jpg](../../sem7/Software%20Design%20and%20Analysis/Sameed%20Ur%20Rehman/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Sameed%20Ur%20Rehman%202026%20Page%2002.jpg)

```text
National University of Computer and Emerging Sciences
Peshawar Campus

Q3: Consider the actors Rider, Campus Administrator, Maintenance Technician, and the System itself

(which auto-verifies account status and calculates fares).
Draw a Use Case Diagram for GreenRide. Your diagram must include: all four actors listed above; at
least 8 use cases(processes) drawn from the scenario; ONE <<include>> relationship; and ONE

you modeled it

<<extend>> relationship (clearly justify, in one sentence next to the relationship, why
{marks 04]

as include vs. extend).

CLO #2: Apply and use UML to develop an analysis model based on requirement specifications

Q4: (a) Draw a Context-Level DFD (Level 0 / DFD-0) for the “Unlock Bike” process, showing the Rider
and the central server's account-verification component as external entities/processes and the data
flows between them (e.g., QR scan data, account status, unlock signal). Then decompose it into a
Level-1 DFD showing at least 3 internal processes: [marks 03)
MLANES (one lane each for Rider and system) for the “End
include: a decision node for “Is wallet balance

t; and correct notations.
[marks 03]

vity Diagram WITH SWI
” process. Your diagram must
th when balance is insufficien

(b) Draw an Acti
Ride and Auto-Deduct Fare
sufficient?”; the alternative top-up pa

Fall 2026 Department of Computer Science Page 2 of 2
```

## Final Taimoor Khan 2019 Page 01.jpg

Source: [sem7/Software Design and Analysis/Taimoor Khan/Finals/Final Taimoor Khan 2019 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Finals/Final%20Taimoor%20Khan%202019%20Page%2001.jpg)

```text
a _—— National University iti

of Computer & Emerging Sciences Peshawar Campus “nam

Student Name: (1. Ali sau Roll No: 6(4
Program: BS(CS)

Semester: Fall-2019

Time Allowed: 03 hours

Course: Object Oriented Analysis and Design

Date: 19/12/2019
Instructor Name: Taimoor Khan

NOTE: Attempt all questions.

Question Sho, domain model and class diagram for the following scenario, [10 + 10 Marks)

4 hockey league is made up of at least four hockey.seams. Each hockey team is composed of six.1o twelve
players. One player captains the team. A team has a,rumber and arecord. Players have a mumber and a
ositian. Hokey teams play games against each other. Each game has a score and location Teams are
id by.acoach A coach has a level of accreditation and a number of vears of experience. One
coach can couch multiple teams. Coaches and players have names and addresses.

‘Question 2: Draw system sequence diagram for the following scenario. Write operation contracts and draw
‘operation contract diagram for the system event ‘selecting ingrediemts’. (10+ 5 + 10 Marks}

This cooking App will advise the recipe of cooking food. but, not tell you the ingredients. Infact, it will first
ask the users about the available ingredients and will come up with a dish that can be made with those
ingredients on its own, so that the user won't have to rush for other additives,

Pan 3: Draw use case diagram having all requirements and the associated actors. {10 Marks}

Find a tutor in your locality App helps to find tuors in a given city. Within a city the tutors may be searched
for specific skills. and experience. A list of relevant utors is retumed. Students can visit tutor profiles and

ad their reviews. A student can request for the services of a tutor mentioning location and timing. The tutor
‘may accept. reject or respond with a query: Students are allowed to.review tutors after completing the course

from them,

Question 4: Draw sequence diagram for the following scenario, Draw partitioned activity diagram as well
[10 + 10 Marks]

Promotion is being offered. on items that are relatively steady. in-sale. The items on promotion have their
prices Gut down by a given percentage whencourchased.in bulk. The system should check whether the items
Circhaved are gn promotion and is gare than the quantity required for promotion, the amount is deducted by
the given percentage to lower the price. Other items are sold normally.

Note: Possible classes can be Item. Sale, Promotion.

Question 5: Briefly answer the following, [5 + 5+ 5+5+5 Marks}
47, Considering GRASP patterns, what is the impact of information expert on cohesion and coupling.
16 What classes can create objects of other classes following the creator pattern.

Differentiate between the types of requirements. : :
'Y Differentiate between strict and relaxed layered logical architecture of a software.

ey What are the advantages of auile process models.
```

## Sessional 1 (S1) Taimoor Khan 2019 Page 01.jpg

Source: [sem7/Software Design and Analysis/Taimoor Khan/Sessional 1 (S1)/Sessional 1 (S1) Taimoor Khan 2019 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Taimoor%20Khan%202019%20Page%2001.jpg)

```text
onlay
National University Ay

of Computer & Emer:

Gj
oma

Student Name: M_Ahaava Roll No:_PIF-6/G2

Examination: Sessional-I
Total Marks: 30 Weightage: 10
Date: 23/09/2019

Instructor Name: Taimoor Khan

Sciences Peshawar

Time Allowed: | hour
Course: Object Oriented Analysis and Design

NOTE: Attempt all questions.

Scenario: In order to publish a story book, the writer drafts a story that is.reviewed by the  proofreader. Then
the editor suggest changes to the story. The changes are incorporated by the writer. The revisions may undergo
multiple cycles. Finally, the editor proceeds with the publication process.

Note: Answer the first two question for the given scenario.

Questiow“1: Write Use ease for publishing a story book using the above scenario. It should have the following
information. [10 Marks]
Title

Primary actor:

Secondary actor(s):

Stakeholders: is
Precondition: >

Main success scenario:
Post-condition:

VA i j
Question 2: Identify entities and their attributes from the above scenario. [5 Marks}

Question 3: What are the specific properties of Rational Unified Process Model that distinguish it from other

agile process models like Extreme programming. What are the RUP recommendations for the umbrella
activities.’(:9 Marks)

Question 4: Which problem of waterfall model is addressed by rapid prototyping model, [5 Marks}
```

## Sessional 2 Taimoor Khan 2019 Page 01.jpg

Source: [sem7/Software Design and Analysis/Taimoor Khan/Sessional2/Sessional 2 Taimoor Khan 2019 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional2/Sessional%202%20Taimoor%20Khan%202019%20Page%2001.jpg)

```text
Fal National University @

of Computer & Emerging Sciences Peshawar Campus Coes

M Also Roll No: _ PJ 7-6 (42

Program: BS(C =) Examination: Sessional-If
Semester: Fall-2019 Total Marks: 30 Weightage: 15
Time Allowed: | hour Date: 30/10/2019

Course: Object Oriented Analysis and Design

Instructor Name: Taimoor Khan
NOTE: Attempt all questions.

Question 1: Briefly answer the following. [5+5+5 Marks]
a) What is the objective of having an inception phase.
b) Which practices are to avoid while at inception phase.

¢) Reason how the elaboration phase of RUP is different from Requirements gathering phase of the water
fall model.

Student Name

Question 2: Draw the following diagrams for the given scenario. [5 + 5 + 5 Marks]
a) Use case diagram
b) Activity diagram
©) Domain model
```

## OOAD ( SDA )-Lab 170 OOAD-Lab-Final.jpg

Source: [sem7/Software Design and Analysis/Unknowns/OOAD ( SDA )-Lab 170 OOAD-Lab-Final.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/OOAD%20%28%20SDA%20%29-Lab%20170%20OOAD-Lab-Final.jpg)

```text
a. National University

2@yi of Computer & Emerging Sciences
¢ ©L309 - Object Oriented Analysis & Design Lab
Pomme (Fall 2019)

Name 11 Ahsan Roll No: PIP =6L42-
‘Total Marks: 55 Instructor: Waqas Ali
Time Allowed: 2 hours Date: 7th December, 2019

Study the following requirements:

Employee Management System
Consider an employee management system of a university. The university wants to store the

information of each of theit employees. They also want to track the job history of the empl
with in the university. For instance, an employees may be transferred from one department to
anther or may have desi in case of a promotion.

‘The university provides on campus accommodation (hostel) to their employees. They also need
to keep track of the on campus hostel rooms (i.e. how many rooms in the hostel, occupied and
free rooms). Accommodation of each employee is maintained as well. An employee might be
shifted from one room to another. Therefore, the keeping track of the accommodation history is

iinportant.
‘The sniversity keeps a record of the departments, The informationfinchude number of student),

‘rooms and labs in each department ete.

1. Identify the classes, attributes and methods that are required for the said implementation.
Define methods so that the implementation is complete rather than partial. Use abstract
‘classes, interfaces and abstract methods where needed,

2, Declare classes to interact with the classes identified in i (first step). So that the user can
effectively use it to enter and/or view necessary information (MVC).

{ (first step), so that javadocs_

3, Write class and member level comments for each class identified
can be generated form the code when needed.

4, Write an exception, the exception is thrown whenever the user tries to assign an
hostel room to another employee and name it OccupiedRoomException.

5. Consider a methow named assignRoom(Employee £, Room r) which assigns a room r to
‘employee e, Write JUnit tests to test this method. The test will fail if a occupied roc
assigned, it should pass otherwise.

‘The End
```

## OOAD( SDA ) 139 OOAD_S1_2022.jpg

Source: [sem7/Software Design and Analysis/Unknowns/OOAD( SDA ) 139 OOAD_S1_2022.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/OOAD%28%20SDA%20%29%20139%20OOAD_S1_2022.jpg)

```text
= National University ig:

of Co hawar Campus h,
mputer & Emerging Sciences Pes! y ”

Student Name:

Program: BS (CS) / BS(SE)
nester: Spring-2022
Allowed: 01 hour
rse: SDA/ OOAD

Question 1: Software as ) e
expansion and maintenance. [5 Marks

Question 2: What ty
gaa tS> gas cane

2. The yaear confirms that the membership and allows to check out books

3. The member tells the system the identity of a book this member is checking out.

The System confirms that the book can be issued, calculates the due date based on whether the member
type that is a faculty member or a student.

5. The System maintains the record of the member issuing the book that is to be returned on the calculated cdi
date. An entry is added into the log file for record.

6. The System generates a receipt of the book issued with the issue and return dates.

7. The member may repeat the process for issuing multiple books.

Question 4: How maintaining a traceability matrix facilitate in the software development process. [5 Marks]
```

## OOAD( SDA ) 140 OOAD_S2_2022.jpg

Source: [sem7/Software Design and Analysis/Unknowns/OOAD( SDA ) 140 OOAD_S2_2022.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/OOAD%28%20SDA%20%29%20140%20OOAD_S2_2022.jpg)

```text
ere mae Prrin te 08

ez,

: ; >.
N e e son Ming

‘ational University Gy:

ot Computer & Emerging Sciences P, 4 wy
Snadeniiec Bing Sciences Peshawar Campus r, mma

ol] No: -

Program: BS(CS
Semester: as a oe a
Time Allowed: 1 hour oo

. j Date: 11" May 2022 ; et
Course: SD Architecture /SD Analysis /OOAD ctor Rane: Dr. M. Taimoor Khan

abey

‘ocess.

fon 1: aie — ionabUnified Pr:
Question 1: What type of activities are emphasized in the elaboration phase of Rational ~~ [10 Marks]

Member, Book,

Question 2: Draw Partitioned activity diagram for the following scenario. The classes are [10 Marks]

Librarian, Issue and Receipt.
Check Out Books

1. The library member enters the identity of his membership.

2. The System confirms that the membership and allows to check out books

3. The member tells the system the identity of a book this member is checking out. $
4. The System confirms that the book can be issued, calculates the due date based on whether the member’s
type that is a faculty member or a student.

5. The System maintains the record of the member issuing the book that is to be returned on the calculated due
date. An entry is added into the log file for record.

6. The System generates a receipt of the book issued with the issue and return dates.

7. The member may repeat the process for issuing multiple books.

Qustion 3: Draw partial domain model for the following scenario. [10 Marks]

K-Mart shopping center The K-Mart shopping center is getting more popular in the locality and the influx of
people is increasin the time. In such a situation it is hard for the management to keep track of ee
pease chee using manual system. They are in desperate need of a computerized system to handle
K-Mart are divided into four categories which are ( iouse-hold
their day to day,w oad. The t : se-ho]
‘manly xpiry dat = No details of the customer are being stored.
( mi - = ed_in
, / something an (order:
aon a(cuspomnes Buys eee Tom the Qrder li

the database comprisin

an An 6rdey is prepare that contains(total number of }
: Side is processed th gugh a transaction that contains items, pri =
if ' >)

sale. The company cuts of the! a
whether some promotion 1s being

deducted fro
life easier for him. He wants to hire you t

r an item and if it is being the case the p
m its price. The manager at K-Mart has high hopes from a computeri
o take care of his trouble.

END teehee
```

## OOAD( SDA ) 142 ooad-Mid.jpg

Source: [sem7/Software Design and Analysis/Unknowns/OOAD( SDA ) 142 ooad-Mid.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/OOAD%28%20SDA%20%29%20142%20ooad-Mid.jpg)

```text
ational University 2g
4h

Mew
U Lega Duttar z
oHNo: yt Gas

Examination: Midterm
Total Marks: 60, Weightage

 Analvsis & Design

NOTE: Auempt all questions

Tilsen 28 & Product are different to other physical products, Elaborate it in terms of change,

expendibility and maintenance. [10 Marks}
does the three perspectives of UML facilitate to design a better software. [10 Marks}

Queyon 2: How
“eria that may be considered in choosing an appropriate process model. [10 Marks]

Quegtiot®3: Discuss the
Qygstion 4: What type of activities are emphasized in the i ht

eee hat type of activities are emphasized in the transition phase of Rational Unified Process
Question 3: Draw use case diagram for the “Check Out Books”
Check Out B
1. The library member tells the System the identity of his membership.
-m confirms that the membership and allows to check out books

2. The Si
3. The member tells the system the identity of a book this member is checking out
4. The System confirms that the book can be issued, calculates the due date based on whether the member's

scenario. [10 Marks]

type that is a faculty member or a student
5. The System maintains the record of the member issuing the book that is to be returned on the caleulated due

date. An entry is added into the log file for record
6. The System generates a receipt of the book issued with the issue and return dates.
The member may repeat the process for issuing multiple books.

Qustion 6: Draw System Sequence Diagram (SSD) for the “Check Out Books” scenario given in Question S.

]

END
```

## OOAD( SDA ) 145 OOSD-S1.jpg

Source: [sem7/Software Design and Analysis/Unknowns/OOAD( SDA ) 145 OOSD-S1.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/OOAD%28%20SDA%20%29%20145%20OOSD-S1.jpg)

```text
National University iq:

ofc

puter &

Emerging Sciences Peshawar Campus

Student Name: M_Ahasava Roll No: _PIF-6/G2
Program: BS(CS)

Semester: Fall-2019

Time Allowed: I hour

Course: Object Oriented Analysis and Design

Examination: Sessional-1
Total Marks: 30 Weightage: 10
Date: 23/09/2019

Instructor Name: Taimoor Khan

Attempt all questions.

Scenario: In order 10 publish a story bank, the writer drafis a story that is reviewed by the proofreader. Then
the editor suggest changes to the story. The changes are incorporated by the writer. The revisions may undergo
‘multiple eycles. Finally, the editor proceeds with the publication procese.

Note: Answer the first ovo question for the given scenario.

Questiow“I: Write Use case for publishing a story book using the above scenario. It should have the following

information. [10 Marks]
Title 2

Primary actor: oa
Secondary actor(s):

Stakeholders: Ze We
Precondition: 5)

Main success scenario:
Post-condition:

Gestio

Question 3: What are the specif
agile process models
activities.’{ 10 Marks)

Identify entities and their attributes from the above scenario. [5 Marks]

properties of Rational Unified Process Model that distinguish it from other
Extreme programming. What are the RUP recommendations for the umbrella

Question 4: Which problem of waterfall model is addressed by rapid prototyping model. [5 Marks]
```

## SDA 151 Final_Spring-2025-1.jpg

Source: [sem7/Software Design and Analysis/Unknowns/SDA 151 Final_Spring-2025-1.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/SDA%20151%20Final_Spring-2025-1.jpg)

```text
_ National University of Computer and Emerging Sciences ¥

= Peshawar Campus
Software Design and Final Exam
Architecture

Total Time (Hrs): 3
Total Marks: 65
SE2002. SE .
a (SE2002, SE2004) Total Questions: 7
I #! pate: May 29" 2025
Course Instructot(s) |
Mr. Haroon Zafar ae
‘on _
Roll No Section = BS = Student Signature
Ow,
Do not write below this line a
Attempt all the questions.
CLO #2:
Q1: Your answer should not exceed more than 5 lines. [10 Marks|
a) Why the over-modularization is bad?

b) Why should the classes be open for extension but closed for modification? Explain.
ce) Whatare Architectural Patterns and how are they different from Design Patterns?
J) Deseribe the Layered Architecture style. What are its benefits and limitations?

CLO # 3: AAS EG

Q2: Write a use case description (Enhanced level) to heat foodtin afmicrowave oven.

5 Marks]
ies
CLO # 3: a2 :
Q3: Consider the following scenario and draw the state transition/machine Gifgran. [10 Marks]
: : ait FO ae

During preflight, the system remains locked until all checklist itemstage verified, fuel quantities exceed
minimum requirements, and no system faults are detected - only Hen does itpertait transftion to taxi
phase. Takeolf initiation demands three goneurrent conditions? active ATG clearance, normal engine
parameters, and proper flap configuration, {he climb phase engages automatically Whe the aircralt
achieves positive rate of climb (£500 ft/min) with nose-up Pitch (>8°) whilgyphe landing gear retraction
sequence triggers at safe radio alte (250 Fle ib : a

Cruise phase management incorporates altitude! bard ifionitoringewhere the system automatically
calculates top-of-descent (TOD) points based on performance data and requires expl ARC clearance
before initiating descent, Approach phases implement strict stabtlity criteria - the final approach state
only transitions to landing when the aircraft maintdins glidestope. deviation within 0/5°, airspeed within
+5 knots of Vref, and visual runway contact’is confirmed, Abnormal transitions like ‘rejetted takeolfs,

a:

‘ Le

or go-arounds activate through priority-interrupt triggers: speed below VI fpr abotts or unstable 1
approach parameters (excessive deviation or windshear warnings) triggering 2 omatie FOGA thrust yor
application, ae pe S wae ue Po? ae &

‘ gens ay i ¥: et han
Spring 2025 Department gf Computer Sdience + y y Rage | OfF ae re)

iW 4 \ (sa) i ‘
, ‘ ‘are
```

## SDA 152 Final_Spring-2025-2.jpg

Source: [sem7/Software Design and Analysis/Unknowns/SDA 152 Final_Spring-2025-2.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/SDA%20152%20Final_Spring-2025-2.jpg)

```text
National University of Computer and Emerging Sciences
Peshawar Campus

Ce) een renee eee Sn
Q4: Consider the following class diagram. [10 Marks]

+ price. double

+ getPrice(Price): doutle

iz L
Cosmetics | L =

Fragrance

+ getTotak)

Each gift hamper contains clothes, a fragrance and multiple cosmetics. The total price depends upon
the individual items included in a hamper. Draw a sequence diagram showing this process.

CLO # 4:

Q5: “Welcome Book Point” would like to establish an internet-based online bookstore. [10 Marks]

The customer can interactively select any book from the categories science, arts and creativity. They
can then examine a short description and price of each book, select the ones they want to purchase and
proceed to paying for them. To complete payment a form must be filled out with shipping and payment
information.

Payment may be done by credit card (Online) or cash on delivery (COD). The customer may write toa
help desk to ask for information. When the order is confirmed, a confirmation email is sent to the
customer with details of the order and a token number. The token number can be used to check the

status of the order using their internet-based online bookstore. The system must verify the customer’s
credentials, request the books from the warehouse, print

an invoice and request a delivery to the
customer. Implement a fanction called PrintBookInfo(), This function will display the-book price and-
description. Implement a function called PrintInvoice(), This function will display the order cost and
date according to the number of books ordered. You are required to use polymorphic behaviour for
- implementing PrintBookInfo() function.

* Draw a class diagrarn which consists of all the classes in your system their attributes and
operations, relationships between the classes, multiplicity specifications, and other model
elements that you find appropriate.

2 Then perform implementation in JAVA according to your design.
Note: Marks will be deducted if there is a mismatch between design an

d implementation.

spring 2025 Department of Computer Science

Page 2 of 3
```

## SDA 153 Final_Spring-2025-3.jpg

Source: [sem7/Software Design and Analysis/Unknowns/SDA 153 Final_Spring-2025-3.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/SDA%20153%20Final_Spring-2025-3.jpg)

```text
resnawar Campus

CLON 4:
Qo: 0) Consider the following design, Identify which SOLID principle is viol
why? Propose a solution to fix the violation in both design and code aspects,

ated and [10 Marks|

Library Manager

Hdd Book (inook):vold
HdeleteBook(n Hook):vold
Hseurehook(s: stein): Hook#
HwenermeRepor( void

hy Consider the following code, Identify which SOLID principle is violated and why? Modify the
code to Vix heviolition,

\ public elaws Account) | public class SavingAccount extend Account} |
protected double balaneg, (Override ‘
public void deposite( double amount) { Public void deposite(double amount) | |

Woamount Oy) super, deposite(amount); |
MNiwow new iN bulunce = 100) |
Neural Armumenttixcepton amount balunge bulance-amount; |
ay | i
| bulines balince samounk |
|
|

CLO M 3;
QT: Tradeseoure, a finaneial trading company, has built a high-specd (rading application [10 Marks]

Hat Wweludes sever independent modules such us the OrderMuuuer, RiskManager, and

MarketDataleod, ach module needs to log erucial activities, including trade executions, risk alerts,
and Market dita updates, Initially, eich module managed its suet Wegeing Richey, which led to
coOmlein Tile writes, inconsistent Joy formats, and difficulties in debugging because of scuttered logs.
Vo address this, the development team decided to Implement a mechanism that would ensure only a
“ngle shiyted Objuut manages all the lowing uetivily across the entire application, Now, all modules
rely on A whared Wntance for Jogging, avoiding duplication and onsuring consistent and centralized logs.
Nhis approach helps improve perormance by avoiding conflicting resources and makes the system
cone to muiniin and debug, However, i's not IMNediately obvious how the shared logging object is
Hanged Lo enmure (here's Only one Of Lin the whole system,

AW) Which design pattern is the most appropriate for the above seenario,

b) Clearly draw the design inplementation of thy dosign pattern selocted for the above seonario,
er GOOD LUCK AD)»

“ely, 2025 Depacinent of Computer Sclance Page dots
```

## SDA 165 SDA_S1_2022(fall).jpg

Source: [sem7/Software Design and Analysis/Unknowns/SDA 165 SDA_S1_2022(fall).jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/SDA%20165%20SDA_S1_2022%28fall%29.jpg)

```text
National University

of Computer & Emerging Scenes Peshawar Comput

BS(CSiS
Fall2022 “eval Matks: 40 Weighage: 15%

Time Allowed | hour Date: 28 Sep 20:

Course: Software Design & Analvsis (CS3008)_ Instructor Name: Usama Musharaf

NOTE: Attempt all questions

‘Question Fie ‘aris [33] Times 2S wins]

‘lie Shsing a web-bsed apliton intended or online resers. The ml site of his plein iso make
‘Has lor gr wold make searching. iin. adsl of spade eater 1 consis sepia Sesh
ine orth e's Sec for poco ei ness: Te Seach gine wl provide ie Bulate poss ae
ihe as oat The ere the view the empl seein each ou Thy ean alo view the pro
Sh ais wae ate eis The pplication lu rove 8 Sn ab ete so that 9 ser cana rod othe
"hopin cam ning te tm lt he shopping eon. Cases en ere rai onthe Se nd py ui
en! uns ne card o debi cre. Whe tomer pavides thr car eal, we wan 1 aE. 8
‘vig guy d degecce sn, an then send te deals pays gen fr pees

ran oer ing! enine shopping se

1 Sie sone nr-factions reqeiemens by sabi i wih fenton eement.

ars (10) Times mi

ierntiate between (Max oF lines)
“Sofware Design and Aree
{Soave and incremental Process Model
een lation ab Arai
include an Extend reatonhipof Use Case

“Question v3 Mais [25] Timer [20 ming)

see Sef lone ance uum ist kep thane str nthe artes ofthe Rane A homeo
TST pe th appepae bowser toe lyon he See neste Byenering Ws rei sch
ses scuore e HO ge tliat. Once te sation pcr nc the HO can have aes al
oe a ale Stone sytem. To me pec camer iw HO set lle” fm
osu botany goed andthe sph. ane adhe fp fhe pes, HO Wen ees
ee ne cated Aterainc, HO cn sk thea aos om al emer smuoneos
ne ean wher vewng coc Once he HO canes ane he Set Sue” a nee
a ny wif tht eed by sani DIF MO wo Sh ames Ree Se,
SE» nal ewig wag dap. ad the fp fhe ae dpe gin, HO ber

a
CSET cies har ee need A ge views window ape

dey ats rom the senso ven boven lk teats wo ats by wing n aprons UML gam

.g090 wweKs

Sosa eg Analysis (C3008)
```

## SDA 168 SDA_S2_2023.jpg

Source: [sem7/Software Design and Analysis/Unknowns/SDA 168 SDA_S2_2023.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/SDA%20168%20SDA_S2_2023.jpg)

```text
‘Student Name:
Program: BS(CS)-S
Semester: Fall-2023
Time Allowed: | hour

National University

of Computer & Emerging Seiences Peshawar Campus

Course: Software Design & Analysis (CS3004)

NOTE: Attempt all questions.

ct
‘mas
Roll No:

Examination: Sessional-If

Total Marks: 40 Weightage: 15%
Date: 11 Nov 2023,

Instructor Name: Usama Musharaf-

[Question # CLO

Online Book Store:

Consider an online hook store whee the system shoul allow customer to browse Books, ald them to their a
purchases, Each book fas atbutes sich a tt, author
ook thee wishlist, and review books they have purchased

1. Identify a possible set of objects and thir atributs 3].

Identify possible associations between the identified set of objects [3].
‘Draw a fial design model (ready to code) based on a class diagram finalizing atrbutes and function (8).
Draw a sequence diagram representing how objects are interacting for any one ofthe usecase of your own choice [6]

Note: Your sequence diagram should make sense when compared with the clas diagram.

[Question #2: clos

Marks: [10] Time: [10 mins}

+ Comment on the code in terms of design flexibility and reusability. Justify your answer wih a solid reason.

<class ClassA {
private ClassB classB)
se

publi ClasA0
clasB = new ClassB;

ee

publi oid
doSomithingInClassA0
System out printn("CassA is
boing someting”)
las doSomethinghnClassB;
)

clas CasB
private CassA class

public ClassB0) {
classA = nev CassAQ;

)

public void
<doSomethingInClsssB(){

‘Sstem.out printin("ClassB is
doing something”),

<lassA.doSomethingInClassAQ);,
}

)

‘ible class Main (
public static void main(String}
a) (
CClassA objectA =new
ChassA0;

bjectA doSomethinglnClassAQ:

[Question # 3: CLO:

Marks: (10) Time: (10 mins]

+ Suppose you are designing a system for managing diferent tyes of vehicles in ansporation company. How would

you tse composition over inheritance to create exible and maintainable

fcsgn? Provide an example of how you would

Software Design & Analysis (C3004)

ose objects instead of relying on deep class hierarchies?
pO OUNCE Sen cas ECON
```

## SDA 169 SDA_Sessional-1.jpg

Source: [sem7/Software Design and Analysis/Unknowns/SDA 169 SDA_Sessional-1.jpg](../../sem7/Software%20Design%20and%20Analysis/Unknowns/SDA%20169%20SDA_Sessional-1.jpg)

```text
oot Uhlig,

National Universi %
Niversity I@. 3
of Computer & Emerging Sciences Peshawar Campus %, Md
waa?
Student Name: Roll No:
Program: BS(CS)- —
Semecten mar ieta Examination: Sessional-I
Time Allowed: 1 hour Nien be oO Mi cightage: 157°
Course: Softw: i i .
__ Software Design & Analysis __ , Instructor Name: Usama Musharaf

NOTE: Attempt all questions.

Case Study:

. Consider a Hospital Management System (HMS) that combines all details regarding doctors, patients,
and other administrative staff into one software. HMS allows the patients to register via a registration
module, which gathers and stores all required patient data such as name, gender, CNIC, etc. Patients
can view available appointments, and book an appointment. On the appointment day, the concerned
doctor will diagnose the patient. If the doctor sees that the patient needs any further examinations like
X-Ray, CT Scan, MRI, the system allows the doctor to redirect the patient to the lab assistant to
perform examinations. Furthermore, patients can be admitted on the doctor’s advice. The hospital
consists of several wards and each ward hosts a number of patients. Information about wards includes
a unique name, total numbers of current patients, available slots to admit patients.

Question # 1: : Marks: [4] Time: [10 mins]

Use Case View
« Identify stakeholders and draw their use cases.

| Question #2: = ; Marks: [6] Time: [15 mins]

Process View a
«= Draw aswimlane diagram to link activities with actors.

Marks: [20] Time: [35 mins]

set of objects and their attributes (3).

= Identify possible associat between the identified set of objects.[>] .

= Draw asystem sequen’ | ee representing how objects are interacting {5}.

= Draw a final design model (ready to code) based on a class diagram finalizing attributes and

functions [7]-

Logical View
» Identify a possible

GOOD LUCK)

Software Design & Analysis

—————— ti‘ ies \4 Ae oe -%
```

## Final Usama Musharaf 2022 Page 01.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2022 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202022%20Page%2001.jpg)

```text
National University |

of Computer & Emerging Sciences P

estawar Campus

“ student Name: Roll No:
- BS(CS)-5 sleidc een SCS
Pr Fall-2022 Examination: Final
a pillowedl: 3 HOUTS Fotal Marks: 100 Weightaye: 50%
Te so ware Design & Analysis (CS3004 Date: 24 Dec 2022
' Instructor Name: Usama Musharaf

/

NOTE: Attempt all questions.

Jquestion # 1: CLO-2 Marks: [5] Time: (10 mins]

Actor

Library Management System: A Library lends books and magazines to member, who is registered in the
system. It also maintains the purchase of new books and magazines for the Library. A member can
reserve a book or magazine that is not currently available in the library so that when it is returned or
purchased by the library, that person is notified. The library admin can easily create, replace and delete
information about the books, members, and reservations in the system. The book transactions are stored
in the database. The fine list while the member returns the book after the due date must be generated.

a. Draw ause case diagram by showing actors and their interactions with the system.

Question # 2: CLO-2 Marks: [10] Time: (20 mins] |

Fire Alarming System: The owner of a large multi-stored_building wants to have a computerized fire
alarm system for his building. Smoke detectors and fire alarms would be placed in each room of the
building. The fire alarm system would monitor the status of these smoke detectors. Whenever a_fire
condition is reported by any of the smoke detectors, the fire alarm system should determine the location
at which the fire condition is reported by any of the smoke detectors, and then sound the alarms only in

—_

. —
the neighboring locations. The fire alarm system should also flash an alarm message on the computer
__—_—_——— — Ss

console, ¢
* Object Oriented Analysis is concerned with creating a domain model from the perspective of objects.

For your reference, an object domain model of the banking system is given below in Figure 1.

Your task is to
a. Identify objects for the fire alarm system and find a possible association between objects

(no need to show attributes and methods).
```

## Final Usama Musharaf 2022 Page 02.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2022 Page 02.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202022%20Page%2002.jpg)

```text
Question # 3: CLO-3 Marks: [10] Time: (20 mins)

Cl,

Vending Machine: A vending machine sells ready-to-eat items (chocolate bars, mookics, genes ai
Each item has a price and a name. A customer can buy an item by inserting cash into the machine. Th.
following functional requirements are listed below for the given scenario:

* The vending machine displays a welcome message with all products and prices.

* A person should be able to insert cash into the machine & choose an item.

* The Machine should contirm the inserted cash with the price of the selected item.

* The machine must display an error in case of insufficient cash or an unavailable item.

* Finally, if all the above steps succeed then the user gets the selected item.

Your task is oo
© identify states and draw a class diagram using a state design pattern. Also, reflect
implementation details by showing attributes and methods.
miprementation details | \

| Question # 4: CLO-+ / Marks: [20] Time: [40 mins] |

Suppose we were building the payment module for our ¢-commerce-website. Customers order products
on the site and pay using different payment options like a credit card or a debit card. When a customer
provides their card details, we want to validate it, run it through a third-party fraud detection system. and
then send the details to a payment gateway for processing. The system is designed using the Open-Close
Principle and hence it is open for extension and closes for modification as shown in Figure 2.

Abstract Methods

+send_to. ) payment_gateway() +send_to. )_payment_gateway()

Figure 2 Class Diagram

All is well and our system is processing payments as expected. For example, what if the business decides
to accept Bitcoins or at some point, the marketing team decides to introduce reward points to increase
customer loyalty. Customers get a small number of reward points for each purchase. They can use the
points to buy products on the site. Ideally, we should be able to just add a RewardsCard and Bitcoin
classes that extends the Payment class and be done with it as shown in Figure 3. But we find that adding
it violates the Liskov Substitution Principle!. There are no fraud checks for Reward Cards and no need

to send details to payment gateways.

rm

Software Design & Analysis (CS3004) ;
```

## Final Usama Musharaf 2022 Page 03.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2022 Page 03.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202022%20Page%2003.jpg)

```text
Abstract Class

-name
-card_no
verification_code
rexpiry_date
+vatidate()
|+fraud_cheeks()

+send_to_payment gate
eg e. oe ee
an ©) 3

i
i CreditCard

Abstract Methods

ay

DebitCard

: RewardCard
aap +operation1()
pafraud_cheok() +operation2()

|xsend_to_payment_ gateway() +operation3()

Adding these two classes voilates
Liskov Substitution Principle

Figure 3 Class Diagram

* How can we fix the design that should be ideal for maintainability? Re-Structure the design and also

write some justification about your strategy. While refactoring the design, avoid multi-level

inheritance as it can lead our design towards complexity.

Question +5: CLO-4 Marks: [20] Time: [40 mins] |

cess of restructuring existing design/code without changing its external
behavior. As a software designer, you might come across a situation where you need to improve the

quality of an existing design. Consider the following design, in which a user creates a post, and. then the
diagram (see Figure 4) and code snippet are given for your

Scftware Refactoring is the pro

post content gets saved into MySql. A class
reference.

CreatePost

Figure 4 Class Diagram

are Desitm & Analysis (C$3004)
```

## Final Usama Musharaf 2022 Page 04.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2022 Page 04.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202022%20Page%2004.jpg)

```text
]

Code Snippet

saben inchs naeamnanttengnmsccmti ni Sn a cada selene Seenccrgcesthnatecbbcton initiation
public class Create Piast | | public class MvSal {
private int id: String mysqiPost;
private Stang titte:
private String content; public void saverStrng post)
MySal sost, i {

inysqlPost = post:
Systen).oud printin("Post Content saves in MySal database");

> pablic votd createqint id, Siring nitle, String

content) |
a A
this.1d + rd: As
this tide = } end of MySql clase
[SENDA RAED ERR ee REE e HERE

this. content +

| public class Client {

| public static void main(String[] args)

{

| CreatePost createpost = new CreatePost(),

| createpost.create(1,"Inflation", "Inflation in Pakistan.

pettic vod cispiayi){
System eet prmtin("ID " + id) createpost.saveToMysq|();
‘ rani createpost.display(); {

Swstem_oumrprintn( "Title " + ttle);
Sestem.eur.printini “Content " + content); } !
: } /end of client class

Sond of CrearePost class

AARP ESSERE ETERS ERNE EERE OEE OER

In the given code snippet. it can be observed that there are some dependencies. A High-level
module'ciass (CreatePost) is depending on the low-level module/class (MySql) or in other words,
ding on details which is a violation of the dependency inversion principle.

The process of storing post content in the Mysql database is tightly coupled with some particular
implementations (save () function of MySaql class). In the future, if we want to save a post in MongoDB
or ‘some other database, we will have to modify our existing code (CreatePost class) which is also a
<iolation of the open-close principle. Once we start messing with code that is already written and tested.

there are more chances to introduce bugs.

Your task is ; ;
a To refactor the design and code to convert strong coupling to weak coupling by using the

Dependency Inversion Principle.

abstractions are depen

Marks: [20] Time: [30 mius]

Question #6: CLO-S

ATM System:

A focal bank intends to. install a new automated teller machine (ATM) to allow users (i.e., bank
customers) to perform basic financial transactions. ATM users should be able to view their account
balance, withdraw cash (i.¢., take money out of an account) and deposit funds (i.c., place money into an
account). Consider the class diagram in Figure 5 for your reference:

Software Design & Analysis (C$3004) i
```

## Final Usama Musharaf 2022 Page 05.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2022 Page 05.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202022%20Page%2005.jpg)

```text
/ Figure 5 Class Diagram
Your task is to write a complete java code according to the design constraints mentioned below.
* Fach class should have a single responsibility.

* Behaviour of the system should be open for extension bul

t closed for modifications as shown in

Figure 5
* Use Factory Design Pattern for the delegation of object creation to achieve loose coupling.
Note: You may make your own intuition about methods/functions.

Marks: [15] Time: (20 mins]

(Question #7: CLO-5

a class and provides a global point of
Question # 6 and write a java code to

f
Singieton Design Pattern ensures that there is only one instance of
access to it. Consider the scenario of an ATM transaction given in
transaction class.

restrict the creation of multiple instances of

GOOD LUCK!

i

‘ cL {fm Al

in (Anee

we

SR See

Design & Analysis (053004)
```

## Final Usama Musharaf 2025 Page 01.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2025 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202025%20Page%2001.jpg)

```text
Cad?
if

[

al University of Computer and Emerging Sciences

Nation
Peshawar Campus

Software Design & Analysis Final Exam
Total Time (Hrs): 4

(cs3004) Total Marks: 80
pate; January 1" 2026 Total Questions: 8

Course Instructor(s)
Usama Musharaf

a 56 C6

d i 7 E dy
7 Student Signature

Roll No - Section

Do not write below this line
‘Attempt all the questions.

design and its major activities within the software

clo 1: Understand! the role of

development process.
Ql: Differentiate between waterfall and incremental process model in the context of different
he table, [Marks 05)

aspects as given below int

| Waterfall

Risk ee _

| Customer Involv

company is developing an e-commerce platform that supports thousands of
system includes services for user authentication, product catalog, order
and reporting. Initially, the development team focused

Q2: A software
concurrent users. ‘The
processing, inventory management,
mainly on delivering functional features quickly.

After deployment, the system started facing several issues:

® Security vulnerabilities leading to unauthorized access attempts

» Difficulty in modifying the system to introduce new discount strategies

Te Bepartmentof Conipuler Seen ° Page 1 ol 5
```

## Final Usama Musharaf 2025 Page 02.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2025 Page 02.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202025%20Page%2002.jpg)

```text
National University of Computer and Emerging Sciences
Peshawar Campus

* Occasional system downtime during peak traffic
|

° Increased maintenance effort due to tightly coupled components

The organization is’ now reassessing i
sing its Software Devel i i
to better handle quality attributes, 1 <“.

|
Your Task:

Identi i i '
ee eee key quality attributes relevant to this system. For each attribute, specify which
phases they should primarily have been addressed in and justify your choices.

| [Marks 05]

Cl .
! LO 2: Apply and use UML to develop an analysis model based on requirement specifications.

Q3: Based on your experience with any ohline shopping store, from a software engineering
and requirements analysis perspective, congider the following two stakeholders:
|

* Customer |

* Store Administrator |

Your Task:

Draw a Use Case Diagram for the online shopping system that represents the interaction of
above two stakeholders with the system. [Marks 10)

CLO 3: Apply and use different UML notations for software design reflecting implementation

details.

Q4: An online shopping store allows customers to place orders. Each order goes through

multiple states during its lifecycle, such as New, Dispatched, Shipped, and Delivered.
Initially, the system was designed using conditional logic (if-else / switch) inside the Order
class to handle order behavior for different states. [Marks 10].

Your Task:

* Identify the problems with handling all order behaviors in a single class.

* Provide your solution as a class diagram. You do not need to add functions, just draw
the static structure. Write a few lines explaining your design and justify how it
addresses the problems you identified.

Fall 2025 Department of Computer Science Page 2 of S
```

## Final Usama Musharaf 2025 Page 03.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2025 Page 03.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202025%20Page%2003.jpg)

```text
National University of Compute; rid t
' ANG Emerg
Poshawar ¢ .

ClO 4 Implement the ele

“ON Hoel uy TMD ON ONCE antenty dus
oyrarvnry

< Vt I
pprova ley
ested ay Dit € authoritic ‘ 4
ra [Marks 1 >]
Loan Office Ipproves Jaz 219 310,000
* Branch Manager approves loans from $10,009 OO,

Regional Directe

| approver should check if they can approve the

CLO 5: Apply various design principles and patterns to improve the quality of software design.
Q6: Suppose you are developing a Report Generation System fur a
‘6

System, where different departments generate reports for both ac
purposes. The system is

required to support multiple re port
Performance Reports, Attendance Reports, and Fee C ‘ollection Reports
output formats such as PDF, Excel, and HTML, [Marks 10|
REQUIREMENTS: — The system should be flexible enougn to accommodate f
requirements, such as the addition of new report types like Research Publication wane
new output formats like CSV or JSON, To ensure mais tainability

must not be tightly coupled with output formats, This me

should not require any modifications to the existing format-related code,
new output format should not require changes to existing report cla

rts 2

and sca

sans that ac dding

Your Task:

a) Identify the design problem that would occur if on ly

inheritance
report types and output formats in classes as ¢

given Of next page:

Fall 2996

Jopartinent oF 6
```

## Final Usama Musharaf 2025 Page 04.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2025 Page 04.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202025%20Page%2004.jpg)

```text
National University of Camputer and Eme

reing Sciences
|

Peshawar Campus
*  PerlormanceReportPdt, AttendanceRepor bal,
°

Feoltoporthadf
PerformanceReportt tun,

AttendanceReport!tuul, Koohepornttiunl
b) Use the most suitable design pattern to solve this
Also deaw a class diagram Showing

) problem and justify Your answer,
only the structure of the solution,
Note: No need to add functions in the

ass diagram.
Q7: An E-commerce system processes pay

met
in the given code snippet: [Marks 10]

its using Credit Card and Debit Card as shown

|
|

public class OrderService {

|

public class CreditCardPayment {
|
| public void proces

sOrder(String paymentTy
{double amount) {

pe public void pay(double amount) {
System.out.printin('Paid "4 amount +
| | using Credit Card");
| if (paymentType.equals("CREDIT")) { }
CreditCardPayment creditCardPayment = | }
new CreditCardPayment(); ,

creditCardPayment.pay(amount);

public class DebitCardPayment {
} else if (paymentType.equals("DEBIT")

DebitCardPayment dancatennar System.out.printin("Paid "+ amount +"
new DebitCardPayment(); | jusing Debit Card");
debitCardPayment.pay(amount);
}

|

|

| |}

|

public void pay(double amount) {

}

|
The OrderService directly calls CreditCardPayment

shows tight coupling. Adding new payment me

and DebitCardPayment classes which
OrderService class.

thods (PayPal, Crypto) requires modifying
Your task is: |

To convert this high coupling to low coupling. Re-write the code according to your solution,
Hint (SOLID Principles), |

i
|

Fall 2025 Department of Computer Science

Page 4015
```

## Final Usama Musharaf 2025 Page 05.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Finals/Final Usama Musharaf 2025 Page 05.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Finals/Final%20Usama%20Musharaf%202025%20Page%2005.jpg)

```text
\

National University of Computer and Emerging Sciences
Peshawar Carnpus

ga; An e-commerce system is responsible for processing customer orders by performing
al operations. These operations include calculating the total price of an order, applying
pplicable discounts, processing payments, and sending notifications to customers after
successful order placement and save order in database. However, 4 developer has
implemented all of these responsibilities within a single codebase as shown in the code
snippet. [Marks 15]

OrderService {

Calculate discount
if (amount > 1000) {

i

. |

void processOrder(String paymentT ype, double amount) { |
amount = amount * 0.9: i

CARD") (
sing card pay ment”); |

quals("PAYPAL")) {
Processing PayPal payment };

Your task is:

y violations of SOLID principles in the above code.

b) Design a solution (class diagram) without violating SOLID principles.
B 9 g Pp Pp

he
1 st

ocess of placing an order.

proper relationships (association,

)
“a
```

## Sessional 1 (S1) Usama Musharaf 2023 Page 01.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Sessional 1 (S1)/Sessional 1 (S1) Usama Musharaf 2023 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Usama%20Musharaf%202023%20Page%2001.jpg)

```text
iy) National yniversity — lee

Computer nar CMS

S106 Nae ern i “

Soe: BS(6E 9 Me ae

Tine gn 20 Examination: Sessional
oS Date: 11 Mar 202

Insrctor Name: Usana Masaraf

A car rental system is an application that mana
seveal offices

ie the renting of automobiles. A car rental system has
hcty. Hallows the wer to ss and retumn a vehicle
ly located near sitpors or city areas. The car rental system]
Hist of all its cients ina database. The database includes the name,

Rew customer. A member can reserve a car for a ceran mum of days hire a cro rear the esti

Was rented. A member makes afeservationby supplying the pickup

and drop-off locations, the kind of
vehicle, andthe day and time of the reservation.

+ Draw a context diagram ofthe ear rental system,

Identity actors and draw a use ease diagram,
raw an activity diagram for any one of the we cases
```

## Sessional 1 (S1) Usama Musharaf 2025 Page 01.jpg

Source: [sem7/Software Design and Analysis/Usama Musharaf/Sessional 1 (S1)/Sessional 1 (S1) Usama Musharaf 2025 Page 01.jpg](../../sem7/Software%20Design%20and%20Analysis/Usama%20Musharaf/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Usama%20Musharaf%202025%20Page%2001.jpg)

```text
4

National University of Computer and Emerging Sciences »
Peshawar Campus \

Software Design & Analysis  Sessional-! Exam
(CS3004) Total Time (Hrs): il

: 0
Date: September 22" 2925 Katal Marks: .
Course Instructor(s) Total Questions: 8
Usama Musharaf wr
Z Bo 5A)
Roll No Section Student Signature

Do not write below this line
Attempt all the questions.

CLO 1: Understand the role of design and its major activities within the software
development process.

8;

Q1: Differentiate between (max 3 to 4 lines) [Marks 10]
4s

a) Software Design and Architecture
b) Sequential and Incremental Process Model
c) Requirement Elicitation and Analysis

d) Include and Extend relationship of Use Case.

Q2: Software Process Models. [Marks 10]

a) A software company is tasked with building a mission-critical air uraffic control system and
a mobile e-commerce app for a startup. Identify which process model(s) would be most
suitable for each project and justify your choices,

b) A company applied the Waterfall model to develop a social media application. After release
they faced usability issues and user dissatisfaction. Identify the weaknesses of the Waterfall
model that contributed to failure in this case. Also, suggest which alternative process sfbrlel
could have prevented these problems and why. :

Fall 2025 Department of Computer Science Page 1 of 2
```
