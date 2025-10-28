## TC-AGENT-001: Multi-Step Reasoning

### User Prompt:
I need to plan a birthday party for 15 people. Here are my constraints:
- Budget: $300
- Food: Prefer vegetarian options
- Venue: Must be indoors, accessible by public transport
- Time: Next Saturday, 2-5pm

Please:
1. Break down the budget across categories (food, venue, decorations)
2. Suggest 3 potential venues in my city
3. Create a sample menu within budget
4. List decorations needed and their estimated costs

Return your response as structured JSON with these exact fields: budget_breakdown, venues, menu_items, decorations.

### Agent Response: {
"budget_breakdown": {
"total_budget": 300,
"venue": 135,
"food": 140,
"decorations": 25,
"notes": "Assumes booking a 3-hour meeting room at Provo City Library for next Saturday (Nov 1, 2025) 2–5pm at $45/hr. 
provo.municipal.codes
"
},
"venues": [
{
"name": "Provo City Library – Large/Standard Meeting Room",
"address": "550 N University Ave, Provo, UT 84601",
"estimated_cost": 135,
"availability_notes": "Saturday rentals 9:00am–6:00pm, $45/hr with 3-hour minimum—a 2–5pm slot fits. Provo residents get 15% discount per policy. Confirm food rules for your room. 
provo.municipal.codes
+1
",
"transit_notes": "Reachable via UTA FrontRunner to Provo Central + local bus to the library.",
"food_policy": "Library meeting rooms generally allow light refreshments; verify specifics when reserving. 
provo.municipal.codes
",
"why_it_fits": "Indoors, central, transit-accessible, low cost for a 15-person gathering."
},
{
"name": "Spanish Fork Senior Center – Main Hall",
"address": "167 W Center St, Spanish Fork, UT 84660",
"estimated_cost": 150,
"availability_notes": "Saturday blocks: 8am–2pm or 4–10pm only (your 2–5pm timing doesn’t align unless you shift to 4–6pm and book the 4–10pm block). Includes stage, sound system, and serving area with fridge, microwave, sink. 
spanishfork.gov
+1
",
"transit_notes": "UTA buses serve Center St/Main St corridors.",
"food_policy": "Outside food allowed (serve from the designated area). 
spanishfork.gov
",
"why_it_fits": "Spacious indoor hall with kitchen amenities; good if you can adjust time window."
},
{
"name": "Spanish Fork Veteran’s Memorial Building – Banquet Hall/Meeting Room",
"address": "386 N Main St, Spanish Fork, UT 84660",
"estimated_cost": null,
"availability_notes": "Indoor hall with kitchen, tables/chairs; call Parks & Rec to confirm current rates and availability. 
spanishfork.gov
",
"transit_notes": "On Main St; accessible by UTA local bus.",
"food_policy": "Kitchen on-site; outside food typically permitted—confirm when booking. 
spanishfork.gov
",
"why_it_fits": "Indoor, budget-friendly community venue with flexible setup (good for self-catered vegetarian menu)."
}
],
"menu_items": [
{
"item": "Veggie sandwich & pinwheel platter (assorted vegetarian)",
"serves": 15,
"estimated_cost": 30,
"notes": "Grocery/warehouse club platter or DIY with ciabatta, pesto, roasted veg, cheese."
},
{
"item": "Hummus trio with pita wedges",
"serves": 15,
"estimated_cost": 20
},
{
"item": "Fresh veggie tray with dip",
"serves": 15,
"estimated_cost": 15
},
{
"item": "Seasonal fruit tray",
"serves": 15,
"estimated_cost": 15
},
{
"item": "Caprese skewers (tomato–mozzarella–basil)",
"serves": 15,
"estimated_cost": 20
},
{
"item": "Chips & salsa/guacamole",
"serves": 15,
"estimated_cost": 10
},
{
"item": "Cupcakes (24-pack, assorted)",
"serves": 15,
"estimated_cost": 18
},
{
"item": "Drinks: lemonade, sparkling water, still water",
"serves": 15,
"estimated_cost": 12
}
],
"decorations": [
{
"item": "Air-filled balloon garland kit (8–10 ft)",
"estimated_cost": 12
},
{
"item": "‘Happy Birthday’ banner",
"estimated_cost": 6
},
{
"item": "Plastic tablecloths (3) for food/gift/cake tables",
"estimated_cost": 4
},
{
"item": "Birthday candles & cake topper",
"estimated_cost": 2
},
{
"item": "Confetti/sprinkle pack (optional, easy cleanup)",
"estimated_cost": 1
}
]
}