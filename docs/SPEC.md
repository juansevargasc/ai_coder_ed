# Product spec

A project management web app: users sign up, create projects, invite members, and track tasks
on a board, in a list and on a calendar.

## Entities

| Entity | Fields |
|---|---|
| User | id, email (unique), name, password_hash, created_at |
| Project | id, name, description, start_date, end_date, status, priority, owner_id, created_at, updated_at |
| ProjectMember | project_id, user_id, role (`owner` / `co_owner` / `member`), added_at |
| Task | id, project_id, title, description, status, priority, assignee_id (member, nullable), start_date (nullable), due_date (nullable), position (order within its status column), created_by, created_at, updated_at |
| ActivityEvent | id, project_id, task_id (nullable), actor_id, type (`created` / `updated` / `deleted` / `member_added` / ...), field (nullable), old_value (JSONB), new_value (JSONB), created_at |
| ProjectUpdate | id, project_id, author_id, body, created_at |

Rules:
- `end_date >= start_date`. A task's dates should fall within the project's range (warn, don't block).
- The owner is also a ProjectMember row with role `owner`. Exactly one owner per project.

## Enums

- **Project status**: Planned, In progress, On hold, Completed, Cancelled
- **Task status** (board columns, in order): To do, In progress, In review, Blocked, Done
- **Priority** (projects and tasks): Low, Medium, High, Urgent

## Permissions

| Action | Owner | Co-owner | Member | Non-member |
|---|---|---|---|---|
| View project, tasks, timeline | yes | yes | yes | 404 |
| Create / edit / move tasks | yes | yes | yes | - |
| Delete tasks | yes | yes | own tasks only | - |
| Post project updates (notes) | yes | yes | yes | - |
| Edit project fields | yes | yes | no | - |
| Add / remove members, set co-owners | yes | yes (not the owner) | no | - |
| Delete project, transfer ownership | yes | no | no | - |

Non-members get 404 (not 403) so project existence isn't leaked.

## Update log

The project timeline merges two sources, newest first:
1. **ActivityEvent**: written automatically by the service layer on every project, task and member
   change (who, what field, old -> new, when).
2. **ProjectUpdate**: free-text notes posted by members.

## Auth

- Email + password sign-up and login; passwords hashed with argon2.
- Server-side session; the session id is in an httpOnly, SameSite=Lax cookie (Secure in production).
- Logout invalidates the session server-side.

## Views

- **Login / Sign up**
- **Projects**: the projects the user belongs to (card grid or table), filterable by status and priority.
- **Project detail**: overview (fields, owner, co-owners, members) and timeline (update log).
- **Board**: Kanban of the project's tasks by status; drag between columns and reorder within one.
- **List**: sortable/filterable table of tasks (one project, or "My tasks" across projects).
- **Calendar**: month/week; tasks by due date, projects as start -> end spans.
- **Task detail**: side drawer with all fields and the task's activity history.

## MVP order

1. Auth
2. Projects + members
3. Tasks + board
4. List view
5. Activity log / timeline
6. Calendar
