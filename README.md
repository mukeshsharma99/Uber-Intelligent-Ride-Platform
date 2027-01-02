# 🚗 Uber Intelligent Ride Platform

A real-world inspired ride-hailing backend built using **Python, FastAPI, Microservices, PostgreSQL, Redis, Docker, WebSockets, Machine Learning, and AI**.

The project aims to build a scalable ride-hailing platform with independent backend services, real-time driver matching, location tracking, authentication, and intelligent ride management.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| API Documentation | Swagger / OpenAPI |
| Real-Time Communication | WebSockets |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Caching & Geospatial Data | Redis |
| Authentication | JWT, Argon2 |
| API Gateway | NGINX |
| Containerization | Docker |
| Version Control | Git, GitHub |
| Future Technologies | Kafka, AWS, Machine Learning, AI |

---

## 🏗️ Microservices Architecture

The platform follows a microservices architecture where individual services handle specific business responsibilities.

| Service | Port | Responsibility |
|---|---:|---|
| Authentication Service | 8000 | Registration, login, JWT authentication |
| Driver Service | 8001 | Driver profiles and management |
| Ride Service | 8002 | Ride creation and lifecycle management |
| Matching Service | 8004 | Driver availability and nearest-driver matching |
| WebSocket Service | 8005 | Real-time communication between riders and drivers |
| API Gateway | 9000 | Centralized API routing |
| Redis | 6379 | Caching, driver locations and geospatial operations |
| PostgreSQL | 5432 | Relational database |

---

## 📈 Development Progress

### 1. Project Foundation

- [x] Created GitHub repository
- [x] Established project structure
- [x] Created Python virtual environment
- [x] Configured `.gitignore`
- [x] Created README documentation
- [x] Initial GitHub push

### 2. Authentication Service

**Swagger:** http://127.0.0.1:8000/docs

- [x] FastAPI and Uvicorn setup
- [x] Health check endpoint
- [x] APIRouter configuration
- [x] PostgreSQL integration
- [x] SQLAlchemy models
- [x] User registration
- [x] Argon2 password hashing
- [x] User login
- [x] JWT authentication
- [x] JWT expiration
- [x] Bearer token authentication
- [x] Protected user profile endpoint
- [x] User role management
- [x] RIDER, DRIVER and ADMIN role support
- [x] Protected users endpoint
- [x] Tested authentication through Swagger

### 3. Rider Profile Service

**Swagger:** http://127.0.0.1:8000/docs

- [x] Rider database model
- [x] Rider schemas
- [x] Rider profile routes
- [x] Authenticated user integration
- [x] RIDER role validation
- [x] Create rider profile API
- [x] Retrieve rider profile API
- [x] PostgreSQL data verification
- [x] Swagger API testing

### 4. Driver Service

**Swagger:** http://127.0.0.1:8001/docs

- [x] Created Driver Service
- [x] Established application structure
- [x] Created Driver model
- [x] Created drivers database table
- [x] Created Driver schemas
- [x] Implemented Driver profile routes
- [x] Connected Driver Service with PostgreSQL
- [x] Tested Driver profile creation

### 5. Ride Service

**Swagger:** http://127.0.0.1:8002/docs

**Ride Management APIs**

- [x] Created Ride Service
- [x] Created application structure
- [x] Created models, routes, schemas, services and utils
- [x] Configured database connection
- [x] Created Ride model
- [x] Created Ride schema
- [x] Connected PostgreSQL
- [x] Created rides database table
- [x] Implemented `POST /rides/`
- [x] Implemented `GET /rides/`
- [x] Implemented `GET /rides/{ride_id}`
- [x] Implemented `PATCH /rides/{ride_id}/status`
- [x] Added RideStatusUpdate schema
- [x] Implemented ride status validation
- [x] Implemented valid status transition checks
- [x] Tested successful status updates
- [x] Tested invalid status transitions
- [x] Verified HTTP 200 and HTTP 400 responses

### 6. API Gateway – NGINX

**Gateway:** http://127.0.0.1:9000

- [x] Installed NGINX
- [x] Configured NGINX
- [x] Created API Gateway configuration
- [x] Configured port 9000
- [x] Configured backend service upstreams
- [x] Configured authentication, driver and ride service routing

### 7. Matching Service

**Swagger:** http://127.0.0.1:8004/docs

**Matching APIs**

- [x] Created Matching Service
- [x] Established application structure
- [x] Created FastAPI application
- [x] Created routes
- [x] Created schemas
- [x] Implemented matching logic
- [x] Configured Redis connection
- [x] Implemented `GET /health`
- [x] Implemented `POST /match`
- [x] Added available-driver filtering
- [x] Added nearest-driver selection
- [x] Implemented driver location update API
- [x] Implemented driver availability API
- [x] Implemented driver unavailability API
- [x] Tested driver location updates
- [x] Tested driver availability
- [x] Tested driver matching through Swagger

### 8. Redis Integration

**Redis:** localhost:6379

**Docker Container:** `uber-redis`

- [x] Created Redis Docker container
- [x] Configured Redis port 6379
- [x] Started Redis container
- [x] Verified Redis connection using `redis-cli`
- [x] Verified `PING` response (`PONG`)
- [x] Installed Python Redis client
- [x] Configured Redis connection in Matching Service
- [x] Verified Python Redis connection
- [x] Tested Redis SET and GET operations
- [x] Tested Redis EXISTS operation
- [x] Tested Redis expiration using EXPIRE
- [x] Tested Redis TTL
- [x] Tested Redis GEOADD
- [x] Tested Redis GEOPOS
- [x] Tested driver GPS coordinate storage

### 9. WebSocket Service – Real-Time Communication

**Service:** http://127.0.0.1:8005

**Swagger:** http://127.0.0.1:8005/docs

### WebSocket Service

**WebSocket Endpoint:** `ws://127.0.0.1:8005/ws/{client_id}`

- [x] Created WebSocket Service
- [x] Established application folder structure
- [x] Created FastAPI application
- [x] Configured WebSocket router
- [x] Implemented WebSocket connection endpoint
- [x] Implemented client connection acceptance
- [x] Implemented message receiving
- [x] Implemented message sending
- [x] Implemented client disconnection handling
- [x] Implemented health check endpoint
- [x] Started service on port 8005
- [x] Tested WebSocket communication using a Python client
- [x] Implemented Connection Manager
- [x] Tested multiple rider and driver connections
- [x] Implemented message broadcasting
- [x] Integrated Redis Pub/Sub
- [x] Implemented real-time driver location broadcasting
- [-] Implemented real-time ride status notifications
- [ ] Added JWT authentication
- [ ] Implemented reconnection and error handling
- [ ] Added Docker support





## By : Mukesh Kumar 