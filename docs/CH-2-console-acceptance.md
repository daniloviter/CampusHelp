# CH-2: acceptance criteria for ticket submission

This documentation change repeats the Lab 8 Git/Jira integration exercise using console Git.

1. A student supplies a subject, category and description.
2. Empty required fields produce validation feedback without creating a ticket.
3. A valid submission receives a unique ticket number and starts in the `new` state.
4. The student can find the submitted ticket in their own ticket list.
5. The target web service must retain the ticket after a restart.

The current Python prototype stores tickets in memory. A web form and persistent storage are future work. This file records the criteria and does not implement those features.
