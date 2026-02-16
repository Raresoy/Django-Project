--
-- PostgreSQL database dump
--

\restrict vMTxcjp8ZIlBjPAhx4yheO6oX4r6lRFTOJ3tjtTW83tVS78ZTH92fJv5PDCf76m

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
-- Data for Name: lab1_carte; Type: TABLE DATA; Schema: public; Owner: rares
--

INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('cccccccc-cccc-cccc-cccc-cccccccccccc', 'Hamlet', 29.50, 'DISP', '2025-12-09 11:49:10.328094+02', 3, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0007', 'carti/hamlet_PmMAZ5C.png');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', 'Laleaua Neagră', 39.99, 'DISP', '2025-12-09 11:49:10.328094+02', 5, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0006', 'carti/lalea_ok6DWNn.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('99999999-9999-9999-9999-999999999999', 'Levant', 59.99, 'DISP', '2025-12-09 11:49:10.328094+02', 1, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0002', 'carti/levant_Aue9ZZK.jpeg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('77777777-7777-7777-7777-777777777777', 'Metamorfoza', 19.99, 'DISP', '2025-12-09 11:49:10.328094+02', 4, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0004', 'carti/meta_5daqrhy.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('66666666-6666-6666-6666-666666666666', 'Mizerabilii', 89.99, 'DISP', '2025-12-09 11:49:10.328094+02', 3, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0005', 'carti/mize_2PSN6gD.png');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('12121212-1212-1212-1212-121212121212', 'Butcher’s Crossing', 42.99, 'DISP', '2025-12-09 11:49:10.328094+02', 1, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0001', 'carti/buchers_xpjJvmX.png');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('efefefef-efef-efef-efef-efefefefefef', 'Castelul', 31.99, 'DISP', '2025-12-09 11:49:10.328094+02', 4, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0004', 'carti/castelul_iNdYXbe.png');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('55555555-5555-5555-5555-555555555555', 'Nostalgia', 54.99, 'DISP', '2025-12-09 11:49:10.328094+02', 1, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0002', 'carti/nostalgia_mBtvwmM.jpeg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('cdcdcdcd-cdcd-cdcd-cdcd-cdcdcdcdcdcd', 'Cei trei muschetari', 59.99, 'DISP', '2025-12-09 11:49:10.328094+02', 5, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0006', 'carti/ceitrei_J2SxjKp.webp');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('ffffffff-ffff-ffff-ffff-ffffffffffff', 'Don Quixote', 69.99, 'DISP', '2025-12-09 11:49:10.328094+02', 3, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0007', 'carti/don_HDlyjnB.png');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('13131313-1313-1313-1313-131313131313', 'Notre-Dame de Paris', 49.99, 'DISP', '2025-12-09 11:49:10.328094+02', 3, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0003', 'carti/notre_2N0SmCO.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('33333333-3333-3333-3333-333333333333', 'Eu, robotul', 45.50, 'DISP', '2025-12-09 11:49:10.328094+02', 2, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0003', 'carti/robot_tN5Doi3.png');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('eeeeeeee-eeee-eeee-eeee-eeeeeeeeeeee', 'Foundation and Empire', 47.99, 'DISP', '2025-12-09 11:49:10.328094+02', 2, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0003', 'carti/fund_nUGeASD.png');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('44444444-4444-4444-4444-444444444444', 'Procesul', 29.99, 'DISP', '2025-12-09 11:49:10.328094+02', 4, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0004', 'carti/proces_tekLqMG.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('dddddddd-dddd-dddd-dddd-dddddddddddd', 'Fundația', 44.99, 'DISP', '2025-12-09 11:49:10.328094+02', 2, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0003', 'carti/fundro_zA5utyZ.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('88888888-8888-8888-8888-888888888888', 'Regina Margot', 49.99, 'DISP', '2025-12-09 11:49:10.328094+02', 5, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0006', 'carti/margot_OOutgJz.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('22222222-2222-2222-2222-222222222222', 'Solenoid', 79.99, 'DISP', '2025-12-09 11:49:10.328094+02', 1, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0002', 'carti/solenoid_8GsP67e.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('11111111-1111-1111-1111-111111111111', 'Stoner', 39.99, 'DISP', '2025-12-09 11:49:10.328094+02', 1, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0001', 'carti/stoner_XHUZhIv.jpg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('abababab-abab-abab-abab-abababababab', 'The Count of Monte Cristo', 74.99, 'DISP', '2025-12-09 11:49:10.328094+02', 5, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0006', 'carti/count_3NnKymE.jpeg');
INSERT INTO public.lab1_carte (id, titlu, pret, stoc, data_adaugarii, id_categorie_id, id_editura_id, imagine) VALUES ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', 'The Last Day of a Condemned Man', 34.99, 'DISP', '2025-12-09 11:49:10.328094+02', 3, '5f1b1d6e-9a8e-4c9a-b3a7-1e5c91df0005', 'carti/last_7WiHBKW.jpg');


--
-- PostgreSQL database dump complete
--

\unrestrict vMTxcjp8ZIlBjPAhx4yheO6oX4r6lRFTOJ3tjtTW83tVS78ZTH92fJv5PDCf76m

