--
-- PostgreSQL database dump
--

\restrict jwyW4WYKBF8wakcGke83KZFk8wxc2cpCeeGS8oi1k7mpWCxYvlqGoHBLtgYaapI

-- Dumped from database version 15.15
-- Dumped by pg_dump version 15.15

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: meal_logs; Type: TABLE; Schema: public; Owner: lifesync
--

CREATE TABLE public.meal_logs (
    id integer NOT NULL,
    user_id integer,
    meal_name character varying,
    protein_grams double precision,
    carbs_grams double precision,
    fats_grams double precision,
    meal_date timestamp without time zone,
    created_at timestamp without time zone
);


ALTER TABLE public.meal_logs OWNER TO lifesync;

--
-- Name: meal_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: lifesync
--

CREATE SEQUENCE public.meal_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.meal_logs_id_seq OWNER TO lifesync;

--
-- Name: meal_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: lifesync
--

ALTER SEQUENCE public.meal_logs_id_seq OWNED BY public.meal_logs.id;


--
-- Name: notifications; Type: TABLE; Schema: public; Owner: lifesync
--

CREATE TABLE public.notifications (
    id integer NOT NULL,
    user_id integer,
    title character varying,
    body text,
    notification_type character varying,
    is_read boolean,
    created_at timestamp without time zone
);


ALTER TABLE public.notifications OWNER TO lifesync;

--
-- Name: notifications_id_seq; Type: SEQUENCE; Schema: public; Owner: lifesync
--

CREATE SEQUENCE public.notifications_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.notifications_id_seq OWNER TO lifesync;

--
-- Name: notifications_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: lifesync
--

ALTER SEQUENCE public.notifications_id_seq OWNED BY public.notifications.id;


--
-- Name: set_logs; Type: TABLE; Schema: public; Owner: lifesync
--

CREATE TABLE public.set_logs (
    id integer NOT NULL,
    session_id integer,
    exercise_name character varying,
    reps integer,
    weight double precision,
    rpe integer,
    created_at timestamp without time zone
);


ALTER TABLE public.set_logs OWNER TO lifesync;

--
-- Name: set_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: lifesync
--

CREATE SEQUENCE public.set_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.set_logs_id_seq OWNER TO lifesync;

--
-- Name: set_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: lifesync
--

ALTER SEQUENCE public.set_logs_id_seq OWNED BY public.set_logs.id;


--
-- Name: tasks; Type: TABLE; Schema: public; Owner: lifesync
--

CREATE TABLE public.tasks (
    id integer NOT NULL,
    user_id integer,
    title character varying,
    category character varying,
    duration_minutes integer,
    completed boolean,
    created_at timestamp without time zone
);


ALTER TABLE public.tasks OWNER TO lifesync;

--
-- Name: tasks_id_seq; Type: SEQUENCE; Schema: public; Owner: lifesync
--

CREATE SEQUENCE public.tasks_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.tasks_id_seq OWNER TO lifesync;

--
-- Name: tasks_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: lifesync
--

ALTER SEQUENCE public.tasks_id_seq OWNED BY public.tasks.id;


--
-- Name: user_gamification; Type: TABLE; Schema: public; Owner: lifesync
--

CREATE TABLE public.user_gamification (
    user_id integer NOT NULL,
    total_xp integer,
    level integer,
    rank character varying,
    current_streak integer,
    badges character varying,
    updated_at timestamp without time zone
);


ALTER TABLE public.user_gamification OWNER TO lifesync;

--
-- Name: user_gamification_user_id_seq; Type: SEQUENCE; Schema: public; Owner: lifesync
--

CREATE SEQUENCE public.user_gamification_user_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.user_gamification_user_id_seq OWNER TO lifesync;

--
-- Name: user_gamification_user_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: lifesync
--

ALTER SEQUENCE public.user_gamification_user_id_seq OWNED BY public.user_gamification.user_id;


--
-- Name: users; Type: TABLE; Schema: public; Owner: lifesync
--

CREATE TABLE public.users (
    id integer NOT NULL,
    username character varying,
    email character varying,
    password character varying,
    first_name character varying,
    last_name character varying,
    created_at timestamp without time zone,
    updated_at timestamp without time zone
);


ALTER TABLE public.users OWNER TO lifesync;

--
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: lifesync
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.users_id_seq OWNER TO lifesync;

--
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: lifesync
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- Name: workout_sessions; Type: TABLE; Schema: public; Owner: lifesync
--

CREATE TABLE public.workout_sessions (
    id integer NOT NULL,
    user_id integer,
    session_date timestamp without time zone,
    duration_minutes integer,
    total_volume double precision,
    created_at timestamp without time zone
);


ALTER TABLE public.workout_sessions OWNER TO lifesync;

--
-- Name: workout_sessions_id_seq; Type: SEQUENCE; Schema: public; Owner: lifesync
--

CREATE SEQUENCE public.workout_sessions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.workout_sessions_id_seq OWNER TO lifesync;

--
-- Name: workout_sessions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: lifesync
--

ALTER SEQUENCE public.workout_sessions_id_seq OWNED BY public.workout_sessions.id;


--
-- Name: meal_logs id; Type: DEFAULT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.meal_logs ALTER COLUMN id SET DEFAULT nextval('public.meal_logs_id_seq'::regclass);


--
-- Name: notifications id; Type: DEFAULT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.notifications ALTER COLUMN id SET DEFAULT nextval('public.notifications_id_seq'::regclass);


--
-- Name: set_logs id; Type: DEFAULT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.set_logs ALTER COLUMN id SET DEFAULT nextval('public.set_logs_id_seq'::regclass);


--
-- Name: tasks id; Type: DEFAULT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.tasks ALTER COLUMN id SET DEFAULT nextval('public.tasks_id_seq'::regclass);


--
-- Name: user_gamification user_id; Type: DEFAULT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.user_gamification ALTER COLUMN user_id SET DEFAULT nextval('public.user_gamification_user_id_seq'::regclass);


--
-- Name: users id; Type: DEFAULT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- Name: workout_sessions id; Type: DEFAULT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.workout_sessions ALTER COLUMN id SET DEFAULT nextval('public.workout_sessions_id_seq'::regclass);


--
-- Data for Name: meal_logs; Type: TABLE DATA; Schema: public; Owner: lifesync
--

COPY public.meal_logs (id, user_id, meal_name, protein_grams, carbs_grams, fats_grams, meal_date, created_at) FROM stdin;
\.


--
-- Data for Name: notifications; Type: TABLE DATA; Schema: public; Owner: lifesync
--

COPY public.notifications (id, user_id, title, body, notification_type, is_read, created_at) FROM stdin;
\.


--
-- Data for Name: set_logs; Type: TABLE DATA; Schema: public; Owner: lifesync
--

COPY public.set_logs (id, session_id, exercise_name, reps, weight, rpe, created_at) FROM stdin;
1	1	Bench Press	10	185	8	2025-12-23 23:50:32.196328
2	4	Bench Press	10	185	8	2025-12-24 00:21:01.805945
3	5	Squat	8	225	9	2025-12-24 00:25:32.55188
4	6	Deadlift	5	315	10	2025-12-24 00:51:41.561169
\.


--
-- Data for Name: tasks; Type: TABLE DATA; Schema: public; Owner: lifesync
--

COPY public.tasks (id, user_id, title, category, duration_minutes, completed, created_at) FROM stdin;
\.


--
-- Data for Name: user_gamification; Type: TABLE DATA; Schema: public; Owner: lifesync
--

COPY public.user_gamification (user_id, total_xp, level, rank, current_streak, badges, updated_at) FROM stdin;
3	220	1	bronze	1	[]	2025-12-25 00:00:25.43371
\.


--
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: lifesync
--

COPY public.users (id, username, email, password, first_name, last_name, created_at, updated_at) FROM stdin;
1	admin	b.aravindh369@gmail.com	$2b$12$xBGfpg64JELDtz3YrZuNp.W9ogz/ihU8aodxVJibf0bBBD8x7fV6S	Barla	Aravind	2025-12-18 06:29:54.910589	2025-12-18 06:29:54.910592
2	validate_user	validate@example.com	$2b$12$ZmML4/Z8a1utm53lVwINlehrFVD1FCVR/jBtnOz14hO26LIUYiMkC	Val	User	2025-12-23 23:47:36.862026	2025-12-23 23:47:36.862036
3	airflow_tester	airflow_tester@example.com	$2b$12$5zeQnTWHvumQNTufFaicoejIv2jU66QiCjoQdFCzxHee/4c9k43mO	Airflow	Tester	2025-12-24 00:11:28.345911	2025-12-24 00:11:28.345916
4	test1	test@example.com	$2b$12$GMzPOq6KDYZ.HVq21tW7ju5cllzSftD1s0NDgjk/RDGnMfunINRTC	test	1	2025-12-24 21:14:31.813287	2025-12-24 21:14:31.813291
\.


--
-- Data for Name: workout_sessions; Type: TABLE DATA; Schema: public; Owner: lifesync
--

COPY public.workout_sessions (id, user_id, session_date, duration_minutes, total_volume, created_at) FROM stdin;
1	1	2025-12-23 23:37:43.176733	0	1850	2025-12-23 23:50:31.66883
2	3	2025-12-23 23:37:43.176733	0	0	2025-12-24 00:17:27.903283
3	3	2025-12-23 23:37:43.176733	0	0	2025-12-24 00:17:34.301767
4	3	2025-12-23 23:37:43.176733	0	1850	2025-12-24 00:20:57.952088
5	3	2025-12-23 23:37:43.176733	0	1800	2025-12-24 00:25:32.521905
6	3	2025-12-23 23:37:43.176733	0	1575	2025-12-24 00:51:41.511557
\.


--
-- Name: meal_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: lifesync
--

SELECT pg_catalog.setval('public.meal_logs_id_seq', 1, false);


--
-- Name: notifications_id_seq; Type: SEQUENCE SET; Schema: public; Owner: lifesync
--

SELECT pg_catalog.setval('public.notifications_id_seq', 1, false);


--
-- Name: set_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: lifesync
--

SELECT pg_catalog.setval('public.set_logs_id_seq', 4, true);


--
-- Name: tasks_id_seq; Type: SEQUENCE SET; Schema: public; Owner: lifesync
--

SELECT pg_catalog.setval('public.tasks_id_seq', 1, false);


--
-- Name: user_gamification_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: lifesync
--

SELECT pg_catalog.setval('public.user_gamification_user_id_seq', 1, false);


--
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: lifesync
--

SELECT pg_catalog.setval('public.users_id_seq', 4, true);


--
-- Name: workout_sessions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: lifesync
--

SELECT pg_catalog.setval('public.workout_sessions_id_seq', 6, true);


--
-- Name: meal_logs meal_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.meal_logs
    ADD CONSTRAINT meal_logs_pkey PRIMARY KEY (id);


--
-- Name: notifications notifications_pkey; Type: CONSTRAINT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.notifications
    ADD CONSTRAINT notifications_pkey PRIMARY KEY (id);


--
-- Name: set_logs set_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.set_logs
    ADD CONSTRAINT set_logs_pkey PRIMARY KEY (id);


--
-- Name: tasks tasks_pkey; Type: CONSTRAINT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.tasks
    ADD CONSTRAINT tasks_pkey PRIMARY KEY (id);


--
-- Name: user_gamification user_gamification_pkey; Type: CONSTRAINT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.user_gamification
    ADD CONSTRAINT user_gamification_pkey PRIMARY KEY (user_id);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: workout_sessions workout_sessions_pkey; Type: CONSTRAINT; Schema: public; Owner: lifesync
--

ALTER TABLE ONLY public.workout_sessions
    ADD CONSTRAINT workout_sessions_pkey PRIMARY KEY (id);


--
-- Name: ix_users_email; Type: INDEX; Schema: public; Owner: lifesync
--

CREATE UNIQUE INDEX ix_users_email ON public.users USING btree (email);


--
-- Name: ix_users_username; Type: INDEX; Schema: public; Owner: lifesync
--

CREATE UNIQUE INDEX ix_users_username ON public.users USING btree (username);


--
-- PostgreSQL database dump complete
--

\unrestrict jwyW4WYKBF8wakcGke83KZFk8wxc2cpCeeGS8oi1k7mpWCxYvlqGoHBLtgYaapI

