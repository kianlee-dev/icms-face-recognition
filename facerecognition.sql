-- phpMyAdmin SQL Dump
-- version 4.6.6deb5
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Feb 17, 2020 at 09:41 PM
-- Server version: 5.7.28-0ubuntu0.18.04.4
-- PHP Version: 7.2.24-0ubuntu0.18.04.1

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `facerecognition`
--

-- --------------------------------------------------------

--
-- Table structure for table `Student`
--
DROP TABLE IF EXISTS `Enroll`;
DROP TABLE IF EXISTS `LoginHistory`;
DROP TABLE IF EXISTS `CourseMaterials`;
DROP TABLE IF EXISTS `Course`;
DROP TABLE IF EXISTS `Student`;

# Create TABLE 'Student'
CREATE TABLE `Student` (
  `student_id` int NOT NULL,
  `name` varchar(50) NOT NULL,
  `login_time` time NOT NULL,
  `login_date` date NOT NULL,
  `email_address` varchar(50) NOT NULL,
  PRIMARY KEY(`student_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

LOCK TABLES `Student` WRITE;
INSERT INTO `Student` VALUES (1, "JACK", NOW(), '2021-01-20', "abc@gmail.com");
UNLOCK TABLES;


# Create TABLE 'Course'
CREATE TABLE `Course` (
  `course_id` varchar(50) NOT NULL,
  `course_name` varchar(50) NOT NULL,
  `instructor` varchar(50) NOT NULL,
  `classroom` varchar(50) NOT NULL,
  `teacher_message` varchar(100) NOT NULL,
  `course_time` time NOT NULL,
  `course_date` date NOT NULL,
  `zoom_link` varchar(100) NOT NULL,
  PRIMARY KEY(`course_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

LOCK TABLES `Course` WRITE;
INSERT INTO `Course` VALUES ("COMP3278", "Introduction to database management systems", "Dr. Luo Ping"
, "MWT2", "Please bring your textbook to the class.", '14:30:00', '2021-01-20', "https://hku.zoom.us/j/96226740999?pwd=ZER1UUdxSVVhQzNXbXFkUDd3WjRBdz09");
INSERT INTO `Course` VALUES ("COMP3297", "Software Engineering", "Dr. Leo Yeung"
, "CYPP2", "Midterm exam will be held.", '9:30:00', '2021-01-21', "https://hku.zoom.us/j/94904842720?pwd=MEliMjdiTVdLSVZmSTBiZGM1NzZnUT09");
UNLOCK TABLES;

# Create TABLE `CourseMaterials`
CREATE TABLE `CourseMaterials` (
  `course_id` varchar(50),
  `material_link` varchar(100) NOT NULL,
  PRIMARY KEY(`material_link`),
  CONSTRAINT `CID` FOREIGN KEY (`course_id`) REFERENCES Course(`course_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

LOCK TABLES `CourseMaterials` WRITE;
INSERT INTO `CourseMaterials` VALUES ("COMP3278", "https://drive.google.com/file/d/1tAkpL9sBxzEYGsQz3Np98mqAee5WDr_4/view?usp=share_link");
INSERT INTO `CourseMaterials` VALUES ("COMP3278", "https://drive.google.com/file/d/1-quQmVIaiY2xXhULzOBLpAwtG4DQTxcm/view?usp=share_link");
UNLOCK TABLES;

# Create TABLE `LoginHistory`
CREATE TABLE `LoginHistory` (
  `student_id` int NOT NULL,
  `login_time` time NOT NULL,
  `login_date` date NOT NULL,
  `logout_time` time NOT NULL,
  PRIMARY KEY(`login_time`,`login_date`),
  CONSTRAINT `SID` FOREIGN KEY (`student_id`) REFERENCES Student(`student_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

LOCK TABLES `LoginHistory` WRITE;
INSERT INTO `LoginHistory` VALUES (1, '13:34:25', '2021-01-18', '15:38:39');
INSERT INTO `LoginHistory` VALUES (1, '16:22:57', '2021-01-19', '19:42:35');
UNLOCK TABLES;

# Create TABLE `Enroll`
CREATE TABLE `Enroll` ( 
  `student_id` int NOT NULL,
  `course_id` varchar(50),
  CONSTRAINT `SID2` FOREIGN KEY (`student_id`) REFERENCES Student(`student_id`),
  CONSTRAINT `CID2` FOREIGN KEY (`course_id`) REFERENCES Course(`course_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

LOCK TABLES `Enroll` WRITE;
INSERT INTO `Enroll` VALUES (1, "COMP3278");
INSERT INTO `Enroll` VALUES (1, "COMP3297");
UNLOCK TABLES;




/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
