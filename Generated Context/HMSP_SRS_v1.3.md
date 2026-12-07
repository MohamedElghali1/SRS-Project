<!-- Source: Pre-finished SRS/HMSP_SRS_v1.3.docx (text extract) -->
Software Requirements Specification(SRS)
Home Maintenance Service Platform
Version 1.0
Group Members

| # | Student Name | Student ID |
|---|---|---|
| 1 | MohamedElghali Elrasheed SE4 | 241012821 |
| 2 | Mohamed Mustafa SE4 | 241017350 |
| 3 | Ali Esam SE4 | 241006993 |

Table of Contents
Group Members
1. Project Overview
2. Stakeholders & End-Users
2.1 Stakeholders
2.2 End-Users
3. Functional Requirements
4. Non-Functional Requirements
5. Requirements Conflicts & Overlaps
5.2 Part 2 — Identify Conflict and Overlap
6. Interaction Matrix

# 1. Project Overview

The Home Maintenance Service Platform (HMSP) is a web-based marketplace, used from computers and mobile browsers, that connects customers with home maintenance technicians. It uses a client–server design with one central database.
It helps customers find a trusted technician near them for repairs such as plumbing, electrical, AC, appliances, carpentry, painting and cleaning, compare prices, and book the job online.
It also helps technicians find new customers and manage their jobs and earnings in one place.
Today, people find technicians through relatives, neighbours or a number on a sticker, so they cannot compare prices, check quality or keep a record, while technicians depend on word of mouth and lose time on wasted visits.
HMSP solves this by letting customers describe a problem with photos, receive quotations from verified technicians, choose one, book, track the job, pay in the app, and leave a rating.
The first version covers accounts for customers, technicians and administrators, technician verification, the job from request to review, complaints, review moderation, reports and notifications. This document is version 1.0 of the SRS, and diagrams will be added in later versions.

# 2. Stakeholders & End-Users


## 2.1 Stakeholders

A stakeholder is any person, group or organization that has an interest in the system or is affected by it.

| Stakeholder | Interest / Role in the system |
|---|---|
| Customers (Homeowners / Tenants) | Want to find a trusted technician quickly with a clear price. |
| Technicians / Service Providers | Want more customers in their area and an easy way to manage jobs and earnings. |
| Platform Owner (Business) | Funds the system and earns a commission from completed bookings. Cares about trust and growth. |
| Administrators | Run the platform daily: verify technicians, manage categories, solve complaints. |
| Government / Regulators | Data protection law (Egyptian Law No. 151 of 2020) the system has to follow. |


## 2.2 End-Users

End-users are the people who directly interact with the system. We use the same role names across the whole document:

| End-User | Description | Main interactions | Restrictions |
|---|---|---|---|
| Guest | Visitor without an account. | View the landing page and service categories. | Cannot create requests or see technician contact data. |
| Customer | Registered person who needs a home service. | Manage profile and addresses, create requests, compare quotations, book, cancel, pay, review, complain. | Can only see his own requests, bookings and payments. |
| Technician | Registered service provider (individual). | Manage profile, services, areas, availability; quote; update job status; view earnings and reviews. | Cannot receive requests until verified (Approved). |
| Administrator | Employee of the platform. | Manage users, verify technicians, manage categories, monitor bookings, handle complaints, moderate reviews, reports. | Cannot create requests or quotations for other users. |


# 3. Functional Requirements

Functional requirements describe what the system shall do. Each group member first wrote 10 of these 30 requirements on his own, before the group put the full list together.

| ID | Requirement | Written by |
|---|---|---|
| FR-01 | The system shall let a registered user log in and log out. | Mohamed Mustafa |
| FR-02 | The system shall let a customer create a service request with a category, description, address and preferred date. | Ali Esam |
| FR-03 | The system shall only allow payment after the technician marks the job as completed. | MohamedElghali Elrasheed |
| FR-04 | The system shall let a customer edit his profile information. | MohamedElghali Elrasheed |
| FR-05 | The system shall let a customer accept one quotation, which creates a booking. | Mohamed Mustafa |
| FR-06 | The system shall send every new service request to all technicians registered in that category. | Ali Esam |
| FR-07 | The system shall let a technician mark the job as finished when the work is done. | Ali Esam |
| FR-08 | The system shall let a user register as a Customer or a Technician. | Ali Esam |
| FR-09 | The system shall not let a customer cancel a booking after the technician has started traveling to the location. | MohamedElghali Elrasheed |
| FR-10 | The system shall let a technician select the service categories he offers. | Mohamed Mustafa |
| FR-11 | The system shall limit each user to only the pages and actions allowed for his role. | MohamedElghali Elrasheed |
| FR-12 | The system shall send a separate notification to the user for each event that happens (for example a new quotation, an accepted booking or a status change). | Mohamed Mustafa |
| FR-13 | The system shall let a customer view all quotations received for his request, sorted by price. | MohamedElghali Elrasheed |
| FR-14 | The system shall let a customer add, edit and delete his saved addresses. | Ali Esam |
| FR-15 | The system shall let a customer rate and write a review for the technician after the job is completed. | Mohamed Mustafa |
| FR-16 | The system shall let a technician upload his ID for verification before he can accept jobs. | MohamedElghali Elrasheed |
| FR-17 | The system shall let a customer cancel a booking at any time with no restriction. | Ali Esam |
| FR-18 | The system shall check that the email and phone number are unique before registration is completed. | Mohamed Mustafa |
| FR-19 | The system shall group notifications and send them in one email digest every hour. | MohamedElghali Elrasheed |
| FR-20 | The system shall send a service request only to technicians who serve the customer’s area and are free at that time. | Mohamed Mustafa |
| FR-21 | The system shall let a customer track the status of his booking. | Ali Esam |
| FR-22 | The system shall let a customer attach photos to a service request. | MohamedElghali Elrasheed |
| FR-23 | The system shall let a technician edit the list of services he provides. | Ali Esam |
| FR-24 | The system shall require full payment from the customer before the technician starts the job. | Mohamed Mustafa |
| FR-25 | The system shall block a suspended account from logging in and show the reason. | Ali Esam |
| FR-26 | The system shall let a customer compare quotations by price and technician rating before choosing one. | Ali Esam |
| FR-27 | The system shall let a technician update the job status (On the Way, In Progress, Completed). | Mohamed Mustafa |
| FR-28 | The system shall let a user reset a forgotten password using a link sent by email. | MohamedElghali Elrasheed |
| FR-29 | The system shall let a customer send a complaint about any booking. | MohamedElghali Elrasheed |
| FR-30 | The system shall let a customer browse all service categories. | Mohamed Mustafa |


# 4. Non-Functional Requirements

Non-functional requirements describe how the system should perform.

| ID | Requirement |
|---|---|
| NFR-01 | The system shall load any page in under 3 seconds under normal use. |
| NFR-02 | The system shall store all passwords in an encrypted (hashed) form and use HTTPS for all pages and data transfer. |
| NFR-03 | The system shall keep each user’s personal data private and visible only to that user and the admin. |
| NFR-04 | The system shall be online and working at least 99% of the time each month. |
| NFR-05 | The system shall back up the database every day. |
| NFR-06 | The system shall support at least 500 users using it at the same time. |
| NFR-07 | The system shall be simple enough for a new customer to create a request in under 3 minutes. |
| NFR-08 | The system shall support both Arabic and English. |
| NFR-09 | The system shall work correctly on the most common web browsers, on both desktop and mobile screens. |
| NFR-10 | The system shall be built in separate modules so new features can be added easily. |


# 5. Requirements Conflicts & Overlaps

Each group member wrote his 10 functional requirements separately, without checking the other two lists first. When we combined all 30 requirements into one list, we found some of them contradict or repeat each other. We then analyzed the full list together, the same way as the UCR case study.

## 5.2 Part 2 — Identify Conflict and Overlap

Conflict: Two requirements conflict when both cannot be satisfied at the same time as written.
Overlap: Two requirements overlap when they cover closely related or partially repeated functionality.

| Type | Requirements | Reason | Code |
|---|---|---|---|
| Conflict 1 | FR-03 vs FR-24 | FR-03 (Elrasheed) only allows payment after the technician marks the job as completed, while FR-24 (Mustafa) requires full payment before the technician starts the job. Payment cannot happen both before and after the job. | 1 |
| Conflict 2 | FR-06 vs FR-20 | FR-06 (Esam) sends the request to every technician in the category, while FR-20 (Mustafa) sends it only to technicians who serve the customer’s area and are free. A request cannot follow both rules. | 1 |
| Conflict 3 | FR-09 vs FR-17 | FR-09 (Elrasheed) blocks cancellation once the technician has started traveling, while FR-17 (Esam) allows cancellation at any time with no restriction. | 1 |
| Conflict 4 | FR-12 vs FR-19 | FR-12 (Mustafa) sends a separate notification for every event, while FR-19 (Elrasheed) groups notifications into one email digest every hour. The same event cannot be sent both ways. | 1 |
| Overlap 1 | FR-04 vs FR-14 | FR-04 (Elrasheed, edit profile information) and FR-14 (Esam, manage saved addresses) both edit the customer’s personal details; the saved addresses are part of the customer profile. | 1000 |
| Overlap 2 | FR-07 vs FR-27 | FR-07 (Esam, mark the job as finished) is already included inside FR-27 (Mustafa), because “Completed” is one of the statuses. | 1000 |
| Overlap 3 | FR-08 vs FR-18 | FR-18 (Mustafa, check that the email and phone number are unique) is already a step of the registration described in FR-08 (Esam), so the same step is written twice. | 1000 |
| Overlap 4 | FR-10 vs FR-23 | FR-23 (Esam, edit the list of services) is really the same action as FR-10 (Mustafa, select the services he offers), written twice. | 1000 |
| Overlap 5 | FR-13 vs FR-26 | FR-13 (Elrasheed) and FR-26 (Esam) are both about the customer seeing and comparing quotations; they describe closely related screens. | 1000 |
| Overlap 6 | FR-21 vs FR-27 | FR-21 (Esam, track the booking status) shows the status that the technician sets in FR-27 (Mustafa), so both describe the same status updates from two sides. | 1000 |


# 6. Interaction Matrix (30x30, symmetric; only non-zero cells listed to save tokens)

Codes: 1000 = Overlap, 1 = Conflict, 0 = Independent, diagonal = —.

FR-03/FR-24=1, FR-04/FR-14=1000, FR-06/FR-20=1, FR-07/FR-27=1000, FR-08/FR-18=1000, FR-09/FR-17=1, FR-10/FR-23=1000, FR-12/FR-19=1, FR-13/FR-26=1000, FR-21/FR-27=1000
