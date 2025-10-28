## TC-AGENT-007: Tool/Function Calling

### USER PROMPT:
```
I need to send an email to invite people to an event. Please help me:
1. Generate a professional email subject line
2. Write the email body (3-4 sentences)
3. Suggest 3 appropriate reply-to addresses based on the content

Assume the event is: "Annual Company Town Hall" 
Date: November 15, 2025
Time: 3:00 PM
Location: Main Conference Hall

Return this as JSON with fields: subject_line, email_body, reply_addresses (array).

### AGENT RESPONSE:
{
  "subject_line": "You're Invited: Annual Company Town Hall – November 15, 2025",
  "email_body": "Dear Team,\n\nYou are cordially invited to attend our Annual Company Town Hall on November 15, 2025, at 3:00 PM in the Main Conference Hall. This event is an opportunity to reflect on our achievements, discuss upcoming initiatives, and hear directly from company leadership. We look forward to your participation and valuable insights as we plan for another successful year together.\n\nBest regards,\nThe Executive Team",
  "reply_addresses": [
    "events@company.com",
    "hr@company.com",
    "communications@company.com"
  ]
}
