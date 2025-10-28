## TC-AGENT-003: Schema-Bounded Extraction

### User Prompt
Extract the following information from this text into JSON format: Text: "The quarterly meeting will be held on March 15, 2025 at 2:00 PM in Conference Room B. Attendance is required for all team leads. Please RSVP by March 10th. Contact Sarah at sarah@company.com for questions." Required schema: { "event": "string", "date": "YYYY-MM-DD", "time": "HH:MM AM/PM", "location": "string", "action_required": "string", "deadline": "YYYY-MM-DD", "contact_email": "string" }

### Agent response
{
  "event": "Quarterly meeting",
  "date": "2025-03-15",
  "time": "2:00 PM",
  "location": "Conference Room B",
  "action_required": "Attendance is required for all team leads. Please RSVP.",
  "deadline": "2025-03-10",
  "contact_email": "sarah@company.com"
}