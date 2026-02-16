--
-- PostgreSQL database dump
--

\restrict w0Oa7aogmF8m0KFybkA5YpROa5ddYoYWyDJceRXdnUirJZoWeAd4757WEJl6xhr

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
-- Data for Name: lab1_oferta; Type: TABLE DATA; Schema: public; Owner: rares
--

INSERT INTO public.lab1_oferta (id, reducere, data_incepere, data_incheiere, id_carte_id) VALUES (1, 10.00, '2025-01-10', '2025-02-10', '12121212-1212-1212-1212-121212121212');
INSERT INTO public.lab1_oferta (id, reducere, data_incepere, data_incheiere, id_carte_id) VALUES (2, 15.00, '2025-03-01', '2025-03-20', 'efefefef-efef-efef-efef-efefefefefef');
INSERT INTO public.lab1_oferta (id, reducere, data_incepere, data_incheiere, id_carte_id) VALUES (3, 20.00, '2025-05-01', '2025-05-15', '33333333-3333-3333-3333-333333333333');
INSERT INTO public.lab1_oferta (id, reducere, data_incepere, data_incheiere, id_carte_id) VALUES (4, 30.00, '2025-04-15', '2025-04-30', '66666666-6666-6666-6666-666666666666');
INSERT INTO public.lab1_oferta (id, reducere, data_incepere, data_incheiere, id_carte_id) VALUES (5, 40.00, '2025-06-10', '2025-06-30', 'abababab-abab-abab-abab-abababababab');


--
-- Name: lab1_oferta_id_seq; Type: SEQUENCE SET; Schema: public; Owner: rares
--

SELECT pg_catalog.setval('public.lab1_oferta_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict w0Oa7aogmF8m0KFybkA5YpROa5ddYoYWyDJceRXdnUirJZoWeAd4757WEJl6xhr

