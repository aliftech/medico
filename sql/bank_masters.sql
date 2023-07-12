-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jul 12, 2023 at 09:30 AM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.0.28

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `medico`
--

-- --------------------------------------------------------

--
-- Table structure for table `bank_masters`
--

CREATE TABLE `bank_masters` (
  `id_bank` int(11) NOT NULL,
  `bank_code` varchar(255) DEFAULT NULL,
  `bank_name` varchar(255) DEFAULT NULL,
  `bank_street` text DEFAULT NULL,
  `phone` varchar(255) DEFAULT NULL,
  `fax` varchar(255) DEFAULT NULL,
  `website` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  `deleted_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `bank_masters`
--

INSERT INTO `bank_masters` (`id_bank`, `bank_code`, `bank_name`, `bank_street`, `phone`, `fax`, `website`, `created_at`, `updated_at`, `deleted_at`) VALUES
(1, '002', 'PT BANK RAKYAT INDONESIA (PERSERO) Tbk', 'Jl. Jend. Sudirman Kav. 44-46, Jakarta 10210', '(021) 2510244', '(021) 2500077', 'www.bri.co.id', '2023-07-07 10:43:54', '2023-07-07 10:52:23', NULL),
(2, '008', 'PT BANK MANDIRI (PERSERO) Tbk', 'Plaza Mandiri, Jl. Gatot Subroto Kav. 36-38, Jakarta 12190', '(021) 5245006', '(021) 5263459', 'www.bankmandiri.co.id', '2023-07-07 10:53:22', NULL, NULL),
(3, '009', 'PT BANK NEGARA INDONESIA (PERSERO) Tbk', 'Jl. Jend. Sudirman Kav. 1, Jakarta 10220', '(021) 2511218', '(021) 2511221', 'www.bni.co.id', '2023-07-07 10:58:16', NULL, NULL),
(4, '200', 'PT BANK TABUNGAN NEGARA (PERSERO) Tbk', 'Gedung Menara BTN, Jl. Gajah Mada No. 1, Jakarta 10130', '(021) 2310490', '(021) 6346704', 'www.btn.co.id', '2023-07-07 10:59:46', NULL, NULL),
(5, '011', 'PT BANK DANAMON INDONESIA Tbk', 'Menara Bank Danamon, Jl. HR. Rasuna Said Blok C No. 10, Karet Setiabudi, Jakarta Selatan 12940', '(021) 8064 5000', '(021) 80645033', 'www.danamon.co.id', '2023-07-07 11:01:20', NULL, NULL),
(6, '013', 'PT BANK PERMATA Tbk', 'Gedung World Trade Center (WTC) II, Jl. Jend. Sudirman Kav. 29-31 Jakarta 12920', '(021) 5237788', '(021) 5237253', 'www.permatabank.com', '2023-07-07 11:02:44', NULL, NULL),
(7, '014', 'PT BANK CENTRAL ASIA Tbk', 'Menara BCA, Grand Indonesia Jl. M.H Thamrin No. 1, Jakarta 10310', '(021) 2358-8000', '(021) 2358-8300', 'www.bca.co.id', '2023-07-07 11:04:08', NULL, NULL),
(8, '016', 'PT BANK MAYBANK  INDONESIA Tbk', 'Gedung Sentral Senayan 3, Lt. 26, Jl. Asia Afrika No. 8, Gelora Bung Karno - Senayan, Jakarta Pusat 10270', '(021) 29228888', '(021) 29228914', 'www.maybank.co.id', '2023-07-07 11:05:38', NULL, NULL),
(9, '019', 'PT PAN INDONESIA BANK Tbk', 'Panin Bank Centre, Jl. Jend. Sudirman Kav. 1 (Senayan), Jakarta 10270', '(021) 2700545', '(021) 2700340', 'www.panin.co.id', '2023-07-07 11:06:57', NULL, NULL),
(10, '022', 'PT BANK CIMB NIAGA Tbk', 'Graha Niaga / Niaga Tower Jl. Jend. Sudirman Kav. 58, Jakarta 12190', '(021) 2505151', '(021) 2505202', 'www.cimbniaga.com', '2023-07-07 11:08:26', NULL, NULL),
(11, '023', 'PT BANK UOB INDONESIA', 'Gedung UOB Plaza, Jl. M.H. Thamrin No. 10 Jakarta 10230', '(021) 23506000', '(021) 29936632', 'www.uob.co.id', '2023-07-07 11:09:46', NULL, NULL),
(12, '028', 'PT BANK OCBC NISP Tbk', 'OCBC NISP Tower, Jl. Prof.Dr. Satrio Kav. 25, Jakarta Selatan 12950', '(021) 25533888', '(021) 57944000', 'www.ocbcnisp.com', '2023-07-07 11:13:40', NULL, NULL),
(13, '037', 'PT BANK ARTHA GRAHA INTERNASIONAL Tbk', 'Gedung Arha Graha, Lt. 5, Jl. Sudirman Kav. 52-53, Senayan, Jakarta 12190', '(021) 5711095', '(021) 5711084', 'www.arthagraha.com', '2023-07-10 11:16:21', NULL, NULL),
(14, '076', 'PT BANK BUMI ARTA Tbk', 'Jl. KH. Wahid Hasyim No. 234, Jakarta 10250', '(021) 2300893', '(021) 3102632', 'www.bankbba.co.id', '2023-07-10 11:22:45', NULL, NULL),
(15, '087', 'PT BANK HSBC INDONESIA', 'World Trade Centre 1, Lt.3 Jl. Jend Sudirman Kav. 29-31, Karet Kuningan, Setiabudi, Jakarta Selatan 12920', '(021) 25514777', '(021) 52961015', 'www.hsbc.co.id', '2023-07-10 11:24:17', NULL, NULL),
(16, '095', 'PT BANK JTRUST INDONESIA Tbk', 'Gedung Sahid Sudirman Center Lt. 33 Jl. Sudirman No. 86, Jakarta Pusat 10220', '(021) 29261111', '(021) 5224670', 'www.jtrustbank.co.id', '2023-07-10 11:25:47', NULL, NULL),
(17, '097', 'PT BANK MAYAPADA INTERNATIONAL Tbk', 'Mayapada Tower - 2nd Floor, Jl. Jend. Sudirman Kav. 28, Jakarta 12920', '(021) 5212288', '(021) 5211995-965-539-985', 'www.bankmayapada.com', '2023-07-10 11:27:57', NULL, NULL),
(18, '146', 'PT BANK OF INDIA INDONESIA Tbk', 'Jl. H. Samanhudi No. 37, Jakarta 10710', '(021) 3808178', '(021) 3808178', 'www.boiindonesia.co.id', '2023-07-10 11:33:02', NULL, NULL),
(19, '147', 'PT BANK MUAMALAT INDONESIA Tbk', 'Gedung Muamalat Tower  Jl. Prof. Dr. Satrio Kav. 18, Jakarta 10220', '(021) 80666000', '(021) 2511465', 'www.muamalatbank.com', '2023-07-10 11:34:32', NULL, NULL),
(20, '151', 'PT BANK MESTIKA DHARMA Tbk', 'Jl. Zainul Arifin 118, Medan 20153', '(061) 4525800', '(061) 4525800', 'www.bankmestika.co.id', '2023-07-10 11:35:55', NULL, NULL),
(21, '152', 'PT BANK SHINHAN INDONESIA', 'Ged. International Financial Centre (IFC) Tower 2 Lt. Dasar, Mezz anine, 30 dan 31 Jl. Jend. Sudirman Kav. 22-23 Jakarta Selatan', '(021) 29751500', '(021) 2311522', 'www.shinhan.co.id', '2023-07-10 11:37:27', NULL, NULL),
(22, '153', 'PT BANK SINARMAS Tbk', 'Sinarmas Land Plaza, Menara I, Lt. 1 &2 Jl. MH. Thamrin Kav. 51, Jakarta 10350', '(021) 31990101', '(021) 31990405', 'www.banksinarmas.co.id', '2023-07-10 11:38:46', NULL, NULL),
(23, '157', 'PT BANK MASPION INDONESIA Tbk', 'Jl. Basuki Rahmat No. 50 - 54, Surabaya', '(031) 5319818', '(031) 3536839', 'www.bankmaspion.co.id', '2023-07-10 11:40:10', NULL, NULL),
(24, '161', 'PT BANK GANESHA Tbk', 'Wisma Hayam Wuruk Lt.1 & 2, Jl. Hayam Wuruk No. 8, Jakarta Pusat', '(021) 29109900', '(021) 29109992', 'www.bankganesha.co.id', '2023-07-10 11:41:22', NULL, NULL),
(25, '164', 'PT BANK ICBC INDONESIA', 'ICBC Tower Lt. 32, Jl. M.H. Thamrin No. 81, Jakarta Pusat', '021-23556000', '(021) 31996016', 'www.icbcindo.com', '2023-07-10 11:42:36', NULL, NULL),
(26, '167', 'PT BANK QNB INDONESIA Tbk', 'Revenue Tower District 8 Lt.8 Jl. Jend. Sudirman Kav. 52-53 Jakarta 12190', '(021) 5155155', '(021) 5155155', 'www.qnb.co.id', '2023-07-10 11:43:56', NULL, NULL),
(27, '212', 'PT BANK WOORI SAUDARA INDONESIA 1906 Tbk', 'Gedung Treasury Tower Lt.26 dan 27 District 8, SCBD Lot.28 Jl. Jend. Sudirman Kav.52 - 53 Jakarta 12190', '(021) 50871906', '(021) 50871900', 'www.bankwoorisaudara.com', '2023-07-10 11:45:31', NULL, NULL),
(28, '426', 'PT BANK MEGA Tbk', 'Menara Bank Mega Lt.15, Jl. Kapten Tendean Kav. 12-14 A, Jakarta 12790', '(021) 7917500', '(021) 79187100', 'www.bankmega.com', '2023-07-10 11:46:44', NULL, NULL),
(29, '441', 'PT BANK KB BUKOPIN Tbk', 'Jl. MT. Haryono Kav. 50-51, Jakarta 12770', '(021) 7989837', '(021) 7980625', 'www.bukopin.co.id', '2023-07-10 11:48:33', NULL, NULL),
(30, '451', 'PT BANK SYARIAH INDONESIA Tbk', 'Gedung The Tower, Jl. Gatot Subroto No.27 Kel. Karet Semanggi, Kec. Setiabudi, Jakarta Selatan 12930', '(021) 3450226', '(021) 3924517', 'www.bankbsi.co.id', '2023-07-10 11:49:55', NULL, NULL),
(31, '484', 'PT BANK KEB HANA INDONESIA', 'Mangkuluhur City Tower One Jl. Jend. Gatot Subroto Kav. 1-3 Kel. Karet Semanggi, Jakarta Selatan', '(021) 5220222', '(021) 50811123', 'www.hanabank.co.id', '2023-07-10 11:51:13', NULL, NULL),
(32, '485', 'PT BANK MNC INTERNASIONAL Tbk', 'Gedung MNC Financial Center, Lt. 6,7,8 Jl. Kebon Sirih Raya No. 27, Jakarta Pusat 10340', '(021) 3919898', '(021) 5701635', 'www.mncbank.co.id', '2023-07-10 11:52:33', NULL, NULL),
(33, '494', 'PT BANK RAYA INDONESIA Tbk', 'Gedung Menara BRILiaN, Lantai 20, Jalan Gatot Subroto No.117A, Menteng Dalam, Tebet, Jakarta Selatan.', '(021) 50931300', '(021) 50931494', 'www.bankraya.co.id', '2023-07-10 11:54:00', NULL, NULL),
(34, '498', 'PT BANK SBI INDONESIA', 'Graha Mandiri, Jl. Imam Bonjol No.61 Lt. 1, Jakarta Pusat 10310', '(021) 39838747', '(021) 3854491', 'www.sbiindo.com', '2023-07-10 11:55:19', NULL, NULL),
(35, '506', 'PT BANK MEGA SYARIAH', 'Menara Mega Syariah, Jl. HR Rasuna Said Kav. 19A, Jakarta 12950', '(021) 29852000', '(021) 29852100', 'www.megasyariah.co.id', '2023-07-10 11:56:45', NULL, NULL),
(36, '555', 'PT BANK INDEX SELINDO', 'Plaza Bank Index Lt. 8 Jl. M. H. Thamrin No. 57 Jakarta Pusat', '(021) 3922328', '(021) 3922336', 'www.bankindex.co.id', '2023-07-11 09:24:03', NULL, NULL),
(37, '553', 'PT BANK HIBANK INDONESIA', 'Gedung Mayora, Jl. Tomang Raya Kav. 21-23, Jakarta 11440', '(021) 5655287-88', '(021) 565 5277', 'www.hibank.co.id', '2023-07-11 09:25:31', NULL, NULL),
(38, '036', 'PT BANK CHINA CONSTRUCTION BANK INDONESIA Tbk', 'Gedung Perkantoran sahid Sudirman Center Lt. 15 Jl. Jenderal Sudirman Kav. 86', '(021) 50821000', '(021) 50821010', 'www.idn.ccb.com', '2023-07-11 09:27:13', NULL, NULL),
(39, '046', 'PT BANK DBS INDONESIA', 'DBS Bank Tower, Lobby Level Lt 33-37 Ciputra World 1, Jl. Prof. Dr. Satrio Kav 3-5 Jakarta 12940', '(021) 29885000', '-', 'www.dbs.com', '2023-07-11 09:28:32', NULL, NULL),
(40, '047', 'PT BANK RESONA PERDANIA', 'Wisma GKBI Suite UG02, 2501 & 2701 Jl. Jend. Sudirman No.28 Bendungan Hilir, Tanah Abang. Jakarta Pusat 10210', '(021) 5701958', '(021) 5701936', 'www.perdania.co.id', '2023-07-11 09:29:52', NULL, NULL),
(41, '048', 'PT BANK MIZUHO INDONESIA', 'Menara Astra, Lantai 53, Jl. Jend. Sudirman Kav. 5-6, Jakarta', '(021) 50910888', '(021) 3926354', 'www.mizuhocbk.co.id', '2023-07-11 09:31:18', NULL, NULL),
(42, '054', 'PT BANK CAPITAL INDONESIA Tbk', 'Gedung Menara Jamsostek Lt. 1 & 6, Jl. Gatot Subroto No. 38 Jakarta Selatan 12710', '(021) 27938989', '(021) 27938900', 'www.bankcapital.co.id', '2023-07-11 09:32:46', NULL, NULL),
(43, '057', 'PT BANK BNP PARIBAS INDONESIA', 'Sequis Tower Lt.28, SCBD Lot 11B Jl. Jenderal Sudirman Kav.71 Jakarta 12190', '(021) 50814789', '(021) 50814790', 'www.bnpparibas.co.id', '2023-07-11 09:34:17', NULL, NULL),
(44, '061', 'PT BANK ANZ INDONESIA', 'World Trade Centre 3, Lt.30-31 Jl. Jend. Sudirman Kav.29-31, Karet Kuningan, Setiabudi, Jakarta Selatan 12920', '(021) 5750300', '(021) 5727447', 'www.anz.com', '2023-07-11 09:35:44', NULL, NULL),
(45, '945', 'PT BANK IBK INDONESIA Tbk', 'Wisma GKBI Suites-UG01 Jl. Jendral Sudirman No. 29, Jakarta', '021-57908888', '-', 'www.bankagris.co.id', '2023-07-11 09:37:02', NULL, NULL),
(46, '947', 'PT BANK ALADIN SYARIAH Tbk', 'Millennium Centennial Center Lt 7 Jl. Jendral Sudirman Kav. 25 Jakarta 12920', '(021) 2506446', '(021) 2506445', 'www.maybanksyariah.co.id', '2023-07-11 09:38:24', NULL, NULL),
(47, '949', 'PT BANK CTBC INDONESIA', 'Tamara Center Lt. 15-17, Jl. Jend. Sudirman Kav. 24, Jakarta 12920', '(021) 25578787', '(021) 5206767', 'www.chinatrust.co.id', '2023-07-11 09:40:07', NULL, NULL),
(48, '950', 'PT BANK COMMONWEALTH', 'Treasury Tower Lt. 65 Lot 28 SCBD, Jl. Jendral Sudirman Kav 52-45, Jakarta Selatan', '(021) 50960000', '(021) 60960140', 'www.commbank.co.id', '2023-07-11 09:41:34', NULL, NULL),
(49, '213', 'PT BANK BTPN Tbk', 'Menara BTPN - CBD Mega Kuningan, Jl. Dr. Ide Anak Agung Gde Agung Kav. 5,5 - 5,6 Jakarta Selatan 12950', '(021) 30026200', '(021) 30026308', 'www.btpn.com', '2023-07-11 09:43:07', NULL, NULL),
(50, '405', 'PT BANK VICTORIA SYARIAH', 'Gd Graha BIP lantai 5 Jl.Gatot Subroto Kav.23 Karet Semanggi Setiabudi Jakarta Selatan', '(021) 5600467', '(021) 57940941', 'www.bankvictoriasyariah.co.id', '2023-07-11 09:44:56', NULL, NULL),
(51, '425', 'PT BANK JABAR BANTEN SYARIAH', 'Jl. Braga No. 135 Bandung', '(022) 4202599', '(022) 4212550', 'www.bjbsyariah.co.id', '2023-07-11 09:46:49', NULL, NULL),
(52, '459', 'PT KROM BANK INDONESIA Tbk', 'Jl. Ir. H. Djuanda No. 137, Bandung', '(022) 2501787', '(022) 4235741', 'www.bankbisnis.id', '2023-07-11 09:48:16', NULL, NULL),
(53, '472', 'PT BANK JASA JAKARTA', 'Jl. Tiang Bendera III No. 26-28-30, Jakarta 11230', '(021) 6902611', '(021) 6902619', 'www.bjj.co.id', '2023-07-11 09:49:34', NULL, NULL),
(54, '490', 'PT BANK NEO COMMERCE Tbk', 'Treasury Tower Lt.60, District 8 SCBD Lot 28, Jl Jendral Sudirman Kav 52-53, Jakarta Selatan', '(021) 3517523', '(021) 3517530', 'www.yudhabhakti.co.id', '2023-07-11 09:51:01', NULL, NULL),
(55, '501', 'PT BANK DIGITAL BCA', 'Gedung The City Tower (TCT) Lt.11 Jl. MH. Thamrin No.81 Kel. Dukuh Atas, Kec. Menteng Jakarta Pusat', '(021) 63864472', '(021) 63864476-63864474', 'www.bcadigital.co.id', '2023-07-11 09:52:43', NULL, NULL),
(56, '503', 'PT BANK NATIONALNOBU Tbk', 'Plaza Semanggi Lt. 9, Jl. Jendral Sudirman Kav. 50 Jakarta', '(021) 25535128', '(021) 6310517', 'www.nobubank.com', '2023-07-11 09:53:52', NULL, NULL),
(57, '513', 'PT BANK INA PERDANA Tbk', 'Wisma BSG, Jl. Abdul Muis No. 40, Jakarta Pusat', '(021) 3859050', '(021) 3859041', 'www.bankina.co.id', '2023-07-11 09:55:22', NULL, NULL),
(58, '517', 'PT BANK PANIN DUBAI SYARIAH Tbk', 'Gd.Panin Life Centre Lt. 3, Jl. Letjend S. Parman Kav 91 Jakarta 11420', '(021) 56956100', '(021) 56956105', 'www.paninbanksyariah.co.id', '2023-07-11 09:56:38', NULL, NULL),
(59, '520', 'PT PRIMA MASTER BANK', 'Jl. Jembatan Merah No. 15-17, Surabaya 60175', '(031) 3531253', '(031) 3520437', 'www.primamasterbank.co.id', '2023-07-11 09:57:55', NULL, NULL),
(60, '521', 'PT BANK KB BUKOPIN SYARIAH', 'Jl. Salemba Raya No. 55, Jakarta', '(021) 2300912', '(021) 3148401', 'wwww.syariahbukopin.co.id', '2023-07-11 09:59:30', NULL, NULL),
(61, '523', 'PT BANK SAHABAT SAMPOERNA', 'Gedung Sampoerna Strategic Square Menara Utara, Lt. Mezzanine Jl. Jend. Sudirman Kav 45 Jakarta', '(021) 57951515', '(021) 57950624', 'www.banksampoerna.com', '2023-07-11 10:01:22', NULL, NULL),
(62, '526', 'PT BANK OKE INDONESIA Tbk', 'Jl. Ir. H. Juanda No. 12, Jakarta 10120', '(021) 2312633', '(021) 2313749', 'www.okbank.co.id', '2023-07-11 10:02:47', NULL, NULL),
(63, '531', 'PT BANK AMAR INDONESIA', 'Jl. Basuki Rahmad No. 109, Surabaya', '(031) 99015959', '(031) 3536839', 'www.amarbank.co.id', '2023-07-11 10:04:46', NULL, NULL),
(64, '535', 'PT BANK SEABANK INDONESIA', 'Gedung IKP RI, Jl. R.P. Suroso No. 21, Jakarta 10330', '(021) 3100422', '(021) 3102970', 'www.bankkesejahteraan.co.id', '2023-07-11 10:06:19', NULL, NULL),
(65, '536', 'PT BANK BCA SYARIAH', 'Jl. Jatinegara Timur No. 72, Jakarta 13310', '(021) 8190072', '(021) 8190826', 'www.bcasyariah.co.id', '2023-07-11 10:07:36', NULL, NULL),
(66, '542', 'PT BANK JAGO TBK', 'Menara BTPN Lt 43,45 dan 46 Jl. Dr. Ide Anak Agung Gde Agung Kav.5,5-5,6 Jakarta Selatan', '(021) 50927460', '-', 'www.jago.com', '2023-07-11 10:08:57', NULL, NULL),
(67, '547', 'PT BANK BTPN SYARIAH Tbk', 'Menara BTPN, Lt. 12 CBD Mega Kuningan, Jl. Dr. Ide Anak Agung Gde Agung Kav. 5.5-5.6 Kel. Kuningan Timur, Jakarta Selatan', '(021) 30026400', '(021) 29021699', 'www.btpnsyariah.com', '2023-07-11 10:10:11', NULL, NULL),
(68, '548', 'PT BANK MULTIARTA SENTOSA Tbk', 'Graha Bank MAS Lt. 3, Jl. Setiabudi Selatan Kav. 7-8, Jakarta Selatan', '(021) 5790 6006', '(021) 5790 6005', 'www.bankmas.co.id', '2023-07-11 10:11:48', NULL, NULL),
(69, '562', 'PT SUPER BANK INDONESIA', 'Revenue Tower Lt.6 SCBD, Lot 13, District 8 Jl. Jend. Sudirman Kav. 52-53 Jakarta.', '(022) 4200808', '(022) 4200277', 'www.superbank.id', '2023-07-11 10:15:03', NULL, NULL),
(70, '566', 'PT BANK VICTORIA INTERNATIONAL Tbk', 'Gedung Graha BIP Lt.10 Jl. Gatot Subroto Kav. 23 Karet Semanggi, Setiabudi Jakarta Selatan 12930', '(021) 5228888', '(021) 5228777', 'www.victoriabank.co.id', '2023-07-11 10:19:19', NULL, NULL),
(71, '567', 'PT ALLO BANK INDONESIA Tbk', 'Menara Bank Mega Lantai 5-6 Jalan Kapten P. Tendean No.12-14A Jakarta 12790', '(021) 3841178', '(021) 6123959-7023', 'www.allobank.co.id', '2023-07-11 10:22:10', NULL, NULL),
(72, '564', 'PT BANK MANDIRI TASPEN', 'Graha Mantap Jalan Proklamasi No. 31  Kel. Pegangsaan, Kec. Menteng, Jakarta Pusat 10320', '(021) 21231772', '(021) 21231984', 'www.bankmantap.co.id', '2023-07-12 10:06:00', NULL, NULL),
(73, '110', 'PT BPD JAWA BARAT DAN BANTEN Tbk', 'Jl. Naripan No. 12 - 14, Bandung 40111', '(022) 4234868', '(022) 4210391', 'www.bankjabar.co.id', '2023-07-12 10:07:28', NULL, NULL),
(74, '111', 'PT BPD DKI', 'Gd. Prasada Sasana Karya Jl. Suryopranoto No. 8, Jakarta Pusat', '(021) 2314567', '(021) 3517660', 'www.bankdki.co.id', '2023-07-12 10:08:47', NULL, NULL),
(75, '112', 'PT BPD DAERAH ISTIMEWA YOGYAKARTA', 'Jl. Tentara Pelajar No. 7, Yogyakarta', '(0274) 561614', '(0274) 562303', 'www.bpddiy.co.id', '2023-07-12 10:10:30', NULL, NULL),
(76, '113', 'PT BPD JAWA TENGAH', 'Gedung Grinatha Jl. Pemuda No. 142, Semarang, Jawa Tengah 50132', '(024) 3547541', '(024) 3540170', 'www.bankjateng.co.id', '2023-07-12 10:11:52', NULL, NULL),
(77, '114', 'PT BPD JAWA TIMUR Tbk', 'Jl. Basuki Rakhmat No. 98-104, Surabaya', '(031) 5310090-99', '(031) 5311055', 'www.bankjatim.co.id', '2023-07-12 10:13:12', NULL, NULL),
(78, '115', 'PT BPD JAMBI', 'Jl. Jend. A. Yani No. 18, Telanaipura, Jambi', '(0741) 60416', '(0741) 64882', 'www.bankjambi.co.id', '2023-07-12 10:14:30', NULL, NULL),
(79, '116', 'PT BANK ACEH SYARIAH', 'Jl. Mr. H. T. Mohd. Hasan Gampong Lancot No. 89 Batoh, Banda Aceh', '(0651) 22966', '(0651) 33565', 'www.bankaceh.co.id', '2023-07-12 10:16:02', NULL, NULL),
(80, '117', 'PT BPD SUMATERA UTARA', 'Jl. Imam Bonjol No. 18, Medan 20152', '(061) 4155100', '(061) 4574153', 'www.banksumut.com', '2023-07-12 10:17:17', NULL, NULL),
(81, '118', 'PT BANK NAGARI', 'Jl. Pemuda No. 21, Padang 25117', '(0751) 25055', '(0751) 37749', 'www.banknagari.co.id', '2023-07-12 10:18:38', NULL, NULL),
(82, '119', 'PT BPD RIAU KEPRI SYARIAH', 'Menara Dang Merdu BRK  Jl. Jend. Sudirman No. 462, Kota Pekanbaru', '(0761) 47070', '(0761) 33397', 'www.brksyariah.co.id', '2023-07-12 10:19:57', NULL, NULL),
(83, '120', 'PT BPD SUMATERA SELATAN DAN BANGKA BELITUNG', 'Jl. Gubernur H. Ahmad Bastari No. 07 Kel. Silaberanti Kec. Seberang Ulu I Jakabaring Palembang', '(0711) 5228080', '(0711) 5228107', 'www.banksumselbabel.com', '2023-07-12 10:21:18', NULL, NULL),
(84, '121', 'PT BPD LAMPUNG', 'Jl. Wolter Monginsidi No. 182, Teluk Betung, Bandar Lampung 35215', '(0721) 487175', '(0721) 485530', 'www.banklampung.co.id', '2023-07-12 10:22:42', NULL, NULL),
(85, '122', 'PT BPD KALIMANTAN SELATAN', 'Jl. Lambung Mangkurat No. 7, Banjarmasin 70111', '(0511) 3350726-28', '(0511) 57330', 'www.bankbpdkalsel.co.id', '2023-07-12 10:23:58', NULL, NULL),
(86, '123', 'PT BPD KALIMANTAN BARAT', 'Jl. Rahadi Oesman No. 10, Pontianak 78117', '(0561) 732148', '(0561) 734351', 'www.bankkalbar.co.id', '2023-07-12 10:25:16', NULL, NULL),
(87, '124', 'PT BPD KALIMANTAN TIMUR DAN KALIMANTAN UTARA', 'Jl. Jend. Sudirman No. 33, Samarinda', '(0541) 735500', '(0541) 735580', 'www.bankkaltim.com', '2023-07-12 10:27:07', NULL, NULL),
(88, '126', 'PT BPD SULAWESI SELATAN DAN SULAWESI BARAT', 'Jl. Dr. Sam Ratulangi No. 16, Makassar 90125', '(0411) 859171', '(0411) 854611', 'www.banksulsel.co.id', '2023-07-12 14:06:48', NULL, NULL),
(89, '127', 'PT BPD SULAWESI UTARA DAN  GORONTALO', 'Jl. Sam Ratulangi No. 9, Manado 95111', '(0431) 861759', '(0431) 846515', 'www.banksulutgo.co.id', '2023-07-12 14:08:21', NULL, NULL),
(90, '128', 'PT BANK NTB SYARIAH', 'Jl. Pejanggik No. 30, Mataram', '(0370) 632177', '(0370) 623527', 'www.bankntb.co.id', '2023-07-12 14:09:43', NULL, NULL),
(91, '129', 'PT BPD BALI', 'Jl. Raya Puputan Niti Mandala, Renon, Denpasar', '(0361) 223301 - 05', '(0361) 229439', 'www.bpdbali.co.id', '2023-07-12 14:11:02', NULL, NULL),
(92, '130', 'PT BPD NUSA TENGGARA TIMUR', 'Jl. W.J. Lalamentik No. 102, Kupang, Nusa Tenggara Timur, 85000', '(0380) 840555', '(0380) 840567', 'www.bpdntt.co.id', '2023-07-12 14:12:17', NULL, NULL),
(93, '131', 'PT BPD MALUKU DAN MALUKU UTARA', 'Jl. Raya Pattimura 9, Ambon 97124', '(0911) 354214', '(0911) 353144', 'www.bankmaluku.co.id', '2023-07-12 14:13:31', NULL, NULL),
(94, '132', 'PT BPD PAPUA', 'Jl. Ahmad Yani 5-7, Jayapura 99111, Kotak Pos 1536', '(0967) 532011', '(0967) 533019', 'www.bankpapua.com', '2023-07-12 14:14:54', NULL, NULL),
(95, '133', 'PT BPD BENGKULU', 'Jl. S. Parman Padang Jati Nomor 57, Kota Bengkulu', '(0736) 341170', '(0736) 21178', 'www.bankbengkulu.co.id', '2023-07-12 14:16:10', NULL, NULL),
(96, '134', 'PT BPD SULAWESI TENGAH', 'Jl. St. Hasanuddin No. 20, Palu', '(0451) 421780', '(0451) 424405', 'www.sulteng.go.id', '2023-07-12 14:17:29', NULL, NULL),
(97, '135', 'PT BPD SULAWESI TENGGARA', 'Jl. May. Jend. Sutoyo No. 95, Kendari, Sulawesi Tenggara', '(0401) 3121526', '(0401) 321568', 'www.banksultra.co.id', '2023-07-12 14:18:46', NULL, NULL),
(98, '137', 'PT BPD BANTEN Tbk', 'Ruko Sembilan No. 8B-9A Jalan Jendral Sudirman, Lingkungan Kemang RT 04 RW 23, Kelurahan Sumur Pecung, Kecamatan Serang, Banten', '(0254) 7917346', '(021) 79199950', 'www.bankbanten.co.id', '2023-07-12 14:20:12', NULL, NULL),
(99, '031', 'CITIBANK N.A.', 'Citibank Tower Lt. 8-11 Pacific Century Place SCBD Lot. 10 Jl. Jend. Sudirman No.52-53 Jakarta 12190', '(021) 80862500', '-', 'www.citibank.co.id', '2023-07-12 14:21:29', NULL, NULL),
(100, '032', 'JP MORGAN CHASE BANK NA', 'Gedung The Energy Lt. 5 & 6, SCBD Lot 11A, JL. Jend. Sudirman Kav 52-53, Jakarta 12190', '(021) 52918000', '(021) 52918211', 'www.jpmorganchase.com', '2023-07-12 14:22:43', NULL, NULL),
(101, '033', 'BANK OF AMERICA N.A', 'Gedung Bursa Efek Jakarta, Tower 2, Lt 23, Jl. Sudirman Kav. 52-53, Jakarta', '(021) 29553700', '(021) 5151407-5158088', 'www.bankofamerica.com', '2023-07-12 14:24:14', NULL, NULL),
(102, '042', 'MUFG BANK LTD', 'Gedung Mid Plaza Lt.1-3, Jl. Jend Sudirman Kav. 10-11, Jakarta 10220', '(021) 5706185', '(021) 5704149-7625', 'www.mufg.co.id', '2023-07-12 14:25:31', NULL, NULL),
(103, '050', 'STANDARD CHARTERED BANK', 'Menara Standard Chartered Bank, Jl. Prof. Dr. Satrio No. 164, Jakarta 12950', '(021) 2550000', '(021) 5722280', 'www.standardchartered.com', '2023-07-12 14:26:44', NULL, NULL),
(104, '067', 'DEUTSCHE BANK AG', 'Deutsche Bank Building, Jl. Imam Bonjol No. 80, Jakarta', '(021) 29644401', '(021) 31935252', 'www.deutsche-bank.co.id/indonesia', '2023-07-12 14:28:20', NULL, NULL),
(105, '069', 'BANK OF CHINA (HONG KONG) LIMITED CABANG JAKARTA', 'Wisma Tamara, Suite 101-201, Jl. Jend. Sudirman Kav. 24, Jakarta', '(021) 5205502', '(021) 5201113', 'www.bankofchina.co.id', '2023-07-12 14:29:38', NULL, NULL);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `bank_masters`
--
ALTER TABLE `bank_masters`
  ADD PRIMARY KEY (`id_bank`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `bank_masters`
--
ALTER TABLE `bank_masters`
  MODIFY `id_bank` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=106;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
