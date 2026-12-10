# AI Improvement Record

## Original Development

I developed the original version through the utilization of previous class assignments and learning modules. By
staying refreshed on those concepts, I was able to incorporate them into my original version of the application. The
only AI usage in this stage was to correct error messages I couldn't fully comprehend. 

## AI Tools Used

The only AI tool used to refine the finished product was ChatGPT.

## Improvements Requested

To fix the error messages, I sent ChatGPT a picture of the error message prompting it to explain the issue without 
providing the revised code so I could troubleshoot without copying. Then, for improvements, I sent Chat a picture of my
code after the Commit and prompted it to make simple improvements to the code in order to make the application more user-friendly and reliable.

## Changes Accepted

For each major accepted change, explain what changed, why you accepted it, and how you verified that you understood it.
- Numerical input validation: I added a get_valid_int() function that uses a while loop and exception handling to repeatedly
request input until the user enters a valid integer. I accepted it to prevent invalid numerical input from crashing the application.
- Duplicate jersey numbers and empty names: This change rejects duplicate jersey numbers and empty player names. I 
accepted the change because it improves roster accuracy.
- Validate attack inputs: This function was added to ensure impossible statistics aren't entered. Before this was added,
the application would allow any value to be entered in for attempts, kills, and errors. However, attempts has to equal more
than kills and errors added together. I accepted this improvement because it protects data from invalid updates.
- CSV file handling: An os module was imported to allow the program to interact with the operating system. I accepted this
change because it made the program more reliable and allows it to still run even when facing certain errors.
- Team Roster: A team roster feature was added to provide users the ability to view the full team roster. I accepted this
improvement because it helps the user know who and what has already been input. 

I verified I understood each of these concepts by first comparing it to our course concepts and previous modules. From 
there, I asked plenty of clarifying questions to gain a deeper understanding on anything I wasn't already familiar with. 
For example, I requested detailed explanations of indentation, function placement, and csv file handling. 

## Changes Rejected or Revised

I rejected formatting changes. When prompting the AI, I asked for simple improvements that left the main structure of my
program intact. Therefore, all the improvements suggested were straightforward and easy to incorporate leaving me without
reason to reject any of the added functions. However, most of the formatting changes, I rejected since they simply weren't
necessary. 

## What I Learned

I developed a much better understanding of exception handling and input validation. I learned how to make an application
work no matter what information is entered by the user. Working with CSV files also helped me better understand how applications
can save information. Overall, the AI-assisted improvements helped give me a deeper, more applicable understanding of the
concepts we covered throughout the semester.