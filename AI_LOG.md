# AI Log

## Starter Project Verification

Prompt: Asked AI to verify the starter Django project setup and make sure the baseline project could run.

Result: AI reviewed the project structure and confirmed the expected starter files and routes were present.

My changes: Added a short starter verification note to the README.

Verification: Checked project status and confirmed starter app structure before making feature changes.

## Supabase Database Connection

Prompt: Asked AI to configure Django to use PostgreSQL with `DATABASE_URL` from environment variables.

Result: AI updated settings to parse `DATABASE_URL` with `dj-database-url` and keep local SQLite fallback for missing values. AI also identified required packages.

My changes: Kept environment-based configuration only and confirmed no hard-coded DB password was written in project files.

Verification: Ran dependency install and Django commands with Supabase `DATABASE_URL`, then confirmed ORM queries were reaching Supabase.

## Generate Mythical Mane Models

Prompt: Asked AI to run `inspectdb` and generate models from existing Supabase tables for the Mythical Mane app.

Result: AI generated unmanaged models in `mythical_mane/models.py` for existing tables (for example `Patient`, `Owner`, `Universe`, `Visit`, `Diagnosis`).

My changes: Kept `managed = False` for inspectdb models and did not convert existing Supabase tables into Django-managed tables.

Verification: Queried sample records from `Patient` with related owner and universe values and confirmed data returned from Supabase.

## Admin Interface Configuration

Prompt: Asked AI to register Mythical Mane models in admin with practical list columns, search, and filters.

Result: AI registered required models and added `list_display`, `search_fields`, `list_filter`, and date hierarchy where suitable.

My changes: Simplified some admin options to keep configuration readable for coursework.

Verification: Confirmed required Mythical Mane models appeared in admin registry and tested edit/write behavior with Supabase-backed data.

## Patient List Page

Prompt: Asked AI to create a `/patients/` page using Tailwind, showing patient name, color, DOB, owner, and universe.

Result: AI added a URL route, a view using `select_related("owner", "universe")`, and a Tailwind template table.

My changes: Kept classes simple and added fallback text when date of birth is blank.

Verification: Ran Django checks, loaded `/patients/`, and confirmed the page displayed patient rows with owner/universe data.

## Django-Created Model and Migration (CareNote)

Prompt: Asked AI to add at least one Django-managed model and migrate it into Supabase.

Result: AI created a `CareNote` model (patient FK, note text, created timestamp, optional follow-up date, resolved flag), registered it in admin, and generated migration files.

My changes: Adjusted migration content so only the new `care_note` table is created and existing inspectdb tables are not recreated.

Verification: Applied migration to Supabase, created at least two `CareNote` rows, and queried them back successfully.
