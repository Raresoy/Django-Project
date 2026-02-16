--
-- PostgreSQL database dump
--

\restrict Dyqj5Q2BuXeQ42lsMKTBiu6PCBl4MwXTkTVhGMfvVevZplVUvPcid7utamk7xkE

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
-- Data for Name: lab1_categorie; Type: TABLE DATA; Schema: public; Owner: rares
--

INSERT INTO public.lab1_categorie (id, nume, descriere, culoare, icon) VALUES (5, 'Istoric', 'Romane istorice și literatură inspirată din evenimente reale', '#e74c3c', 'fa-history');
INSERT INTO public.lab1_categorie (id, nume, descriere, culoare, icon) VALUES (4, 'Filozofie', 'Cărți cu tematică filosofică și existențială', '#1abc9c', 'fa-flask');
INSERT INTO public.lab1_categorie (id, nume, descriere, culoare, icon) VALUES (3, 'Clasică', 'Literatură clasică universală', '#d35400', 'fa-book');
INSERT INTO public.lab1_categorie (id, nume, descriere, culoare, icon) VALUES (2, 'SF', 'Literatură de știință-ficțiune și anticipație', '#16a085', 'fa-rocket');
INSERT INTO public.lab1_categorie (id, nume, descriere, culoare, icon) VALUES (1, 'Ficțiune', 'Romane de ficțiune contemporană și clasică', '#f39c12', 'fa-globe');


--
-- Name: lab1_categorie_id_seq; Type: SEQUENCE SET; Schema: public; Owner: rares
--

SELECT pg_catalog.setval('public.lab1_categorie_id_seq', 1, false);


--
-- PostgreSQL database dump complete
--

\unrestrict Dyqj5Q2BuXeQ42lsMKTBiu6PCBl4MwXTkTVhGMfvVevZplVUvPcid7utamk7xkE

