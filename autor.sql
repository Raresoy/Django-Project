--
-- PostgreSQL database dump
--

\restrict ck50CdEme86Xc9xk0kUeXUOTHUSR7cwy6hgHnn2frefkdmHnDIzQDTetbe6h51M

-- Dumped from database version 18.1
-- Dumped by pg_dump version 18.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: lab1_autor; Type: TABLE DATA; Schema: public; Owner: rares
--

INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (1, 'Williams', 'John', 'EN', '1922-08-29');
INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (2, 'Cărtărescu', 'Mircea', 'RO', '1956-06-01');
INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (3, 'Asimov', 'Isaac', 'EN', '1920-01-02');
INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (4, 'Kafka', 'Franz', 'DE', '1883-07-03');
INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (5, 'Hugo', 'Victor', 'FR', '1802-02-26');
INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (6, 'Dumas', 'Alexandre', 'FR', '1802-07-24');
INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (7, 'Shakespeare', 'William', 'EN', '1564-04-23');
INSERT INTO public.lab1_autor (id, nume, prenume, nationalitate, data_nasterii) VALUES (8, 'de Cervantes', 'Miguel', 'ES', '1547-09-29');


--
-- Name: lab1_autor_id_seq; Type: SEQUENCE SET; Schema: public; Owner: rares
--

SELECT pg_catalog.setval('public.lab1_autor_id_seq', 1, false);


--
-- PostgreSQL database dump complete
--

\unrestrict ck50CdEme86Xc9xk0kUeXUOTHUSR7cwy6hgHnn2frefkdmHnDIzQDTetbe6h51M

