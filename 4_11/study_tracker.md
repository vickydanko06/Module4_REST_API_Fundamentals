API Design: Study Tracker
Version: V1
URL: https://api.studytracker.com/v1

Authentication: JWT Bearer Token
Rate Limit: 100 requests per minute
________________________________________________________________________
**Resources:**
        1. Students - Users who will use the study tracker
        2. Sessions - Study sessions that a user can do/attend
        3. Goals - Goals for a course. Can also be assigned to a session
        4. Courses - the courses available to a student
        5. Trackers - Tracks the progress of a session or a goal

**Endpoints:**
students
    POST /students <-Creates student acount
    GET /students/{student_id} <-Gets specific student profile
    PUT /students/{student_id} <-updates specific student profile
    DELETE /students/{student_id} <-Deletes specific student profile

sessions
    POST /sessions <-creates a new session
    GET /sessions <-lists all sessions
    GET /sessions?course=python <- lists all sessions that have python in the course name
    GET /sessions/{session_id} <- lists a specific sessions details
    GET /sessions/{session_id}/courses/{course_id} <-lists a specific session for a specific course
    PUT /sessions/{session_id} <-update a specific session
    DELETE /sessions/{session_id} <- delete a specific session

Goals
    POST /goals <- creates a goal
    GET /goals <-shows all goals
    GET /goals/{goal_id} <-shows a specific goal
    GET /goals?course=python <-shows goals for courses with the name python
    GET /goals/{goal_id}/session/{session_id} <-see assigned goals to a session
    GET /goals/{goal_id}/courses/{course_id} <-see assigned goals to a course
    PUT /goals/{goal_id} <-update a specific goal
    DELETE /goals/{goal_id} <- delete a specific goal
    DELETE /goals/{goal_id}/session/{session_id} <-delete goal from a session
    DELETE /goals/{goal_id}/courses/{course_id} <-delete goal from a course

Courses
    POST /courses <- create a course
    GET /courses <-list all courses
    GET /courses/{course_id} <-get a specific course
    GET /courses/{course_id}/sessions/{session_id} <-see assigned  sessions to a course
    GET /courses/{course_id}/goals/{goal_id} <-see assigned  courses to a session
    PUT /courses/{course_id}
    DELETE /courses/{course_id}
    DELETE /courses/{course_id}/sessions/{session_id}
    DELETE /courses/{course_id}/goals/{goal_id}

Trackers
    POST /trackers <-creates a tracker
    GET /trackers/{tracker_id} <-gets specific tracker
    GET /trackers/{tracker_id}/sessions/{session_id} <-gets specific tracker for a specific session
    GET /trackers/{tracker_id}/goals/{goal_id}<-gets specific tracker for specific goal
    GET /trackers/courses <-gets all trackers for courses
    PUT /trackers/{tracker_id}<-update specific trackers
    DELETE /trackers/{tracker_id}<-delete specific trackers
    

Schemas (2 GET Request/Response and 2 POST Request/Response):
    1A. POST /students - Request
            {
                "name": "string (required)",
                "email": "string (required, unique)",
                "password": "string (required, min 8 characters)"
            }
    1B. POST /students - Response 201 created
            {
                "student_id": "integer",
                "name": "string",
                "email": "string",
                "created_at": "datetime"
            }
    2A. POST /courses - Request
            {
                "course_name": "string (required)",
                "teacher": "string (required)",
                "meet": "integar (optional)",
                "need_book": "boolean (optional)",
                "notes": "string (optional)"
            }
    2B. POST /users - Response 201 created
            {
                "course_id": "integer",
                "course_name": "string (required)",
                "teacher": "string (required)",
                "meet": "integar (optional)",
                "need_book": "boolean (optional)",
                "notes": "string (optional)"
                "created_at": "datetime"
            }
    3A. GET /sessions/{session_id} - Request 200 ok
            {
                "session_name": "string (required)",
                "description": "string (required)",
                "session_goals" : "string (optional)",
                "notes" : "string (optional)"
            }
    3B. GET /sessions/{session_id}  - Response
            {
                "session_name": "string (required)",
                "description": "string (required)",
                "session_goals" : "string (optional)",
                "session_id" : "integer (required)",
                "notes" : "string (optional)"
            }
    4A. GET /trackers/ - Request
            {
                "tracker_name": "string (required)",
                "description": "string (required)"
            }
    4B. GET /trackers/ - Request 200 ok
            GET /plans/ - Request 200 ok
            {
                "plan_name": "string (required)",
                "description": "string (required)",
                "tracker_id": "integer"
            }

Authentication and Authorization:
    - All endpoints are public and do not require authentication/authorization except the listed endpoints below.
    - Students have their own profile which does not affect other students experiences. This relates to any additons or modifications to goals/trackers or self created sessions.

    Students - authentication needed for all endpoints below
        GET /students/{id} <- Need to be a student to access
        PUT /students/{id} <- Need to be a student to access
        DELETE /students/{id} <- Need to be a student to access
    
    Sessions - authentication needed for all endpoints below
        POST /sessions <- Need to be a student to access
        GET /sessions/{session_id} <- Need to be a student to access
        GET /sessions/{session_id}/courses/{course_id} <- Need to be a student to access
        PUT /sessions/{session_id} <- Need to be a student to access
        DELETE /sessions/{session_id} <- Need to be a student to access
    
    Goals - authentication needed for all endpoints below
        POST /goals <- Need to be a student to access
        GET /goals <- Need to be a student to access
        GET /goals/{goal_id} <- Need to be a student to access
        GET /goals?course=python <- Need to be a student to access
        GET /goals/{goal_id}/session/{session_id} <- Need to be a student to access
        GET /goals/{goal_id}/courses/{course_id} <- Need to be a student to access
        PUT /goals/{goal_id} <- Need to be a student to access
        DELETE /goals/{goal_id} <- Need to be a student to access
        DELETE /goals/{goal_id}/session/{session_id} <- Need to be a student to access
        DELETE /goals/{goal_id}/courses/{course_id} <- Need to be a student to access

    Courses - authentication needed for all endpoints below
        POST /courses <-Need to be an Admin to create
        GET /courses/{course_id}<- Need to be a student to access
        GET /courses/{course_id}/sessions/{session_id}<- Need to be a student to access
        GET /courses/{course_id}/goals/{goal_id}<- Need to be a student to access
        PUT /courses/{course_id}<-Need to be an Admin 
        DELETE /courses/{course_id}<-Need to be an Admin
        DELETE /courses/{course_id}/sessions/{session_id}<- Need to be a student to access
        DELETE /courses/{course_id}/goals/{goal_id}<- Need to be a student to access

    Trackers - authentication needed for all endpoints below
        POST /trackers <- Need to be a student to access
        GET /trackers/{tracker_id} <- Need to be a student to access
        GET /trackers/{tracker_id}/sessions/{session_id} <- Need to be a student to access
        GET /trackers/{tracker_id}/goals/{goal_id} <- Need to be a student to access
        PUT /trackers/{tracker_id} <- Need to be a student to access
        DELETE /trackers/{tracker_id} <- Need to be a student to access

Error Codes:
    201 Created - student, session, goals,courses, or tracker has been completed
    400 Bad Request - missing required fields
    401 Unauthorized - Access is not grandted please login to view
    403 Forbidden - You do not have access to this feature
    404 Not Found - This URI is not found. Please go back
    409 Conflict - student already exsists; session/course already exists. Try again
    500 Internal Error - Server Issue. Please try again later

**Relationships:**
- A student can belong to many courses (many to many)
- A course can have many sessions (1 - many)
- A course can have many goals (1 - many)
- A session can have many goals
- A session can have a tracker
- A goal can have a tracker

**Notes:**
no current notes available. As a second version is developed notes may be possible