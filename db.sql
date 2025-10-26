/*
SQLyog Community v13.0.1 (64 bit)
MySQL - 5.5.20-log : Database - project
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`project` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `project`;

/*Table structure for table `amount_details` */

DROP TABLE IF EXISTS `amount_details`;

CREATE TABLE `amount_details` (
  `Id` int(11) DEFAULT NULL,
  `G_id` int(11) DEFAULT NULL,
  `Bank` varchar(50) DEFAULT NULL,
  `Account_no` varchar(50) DEFAULT NULL,
  `IFSC` varchar(50) DEFAULT NULL,
  `Pay_code` varchar(50) DEFAULT NULL,
  `Balance` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `amount_details` */

/*Table structure for table `bank` */

DROP TABLE IF EXISTS `bank`;

CREATE TABLE `bank` (
  `Id` int(11) NOT NULL AUTO_INCREMENT,
  `Bank` varchar(50) DEFAULT NULL,
  `IFSC` varchar(20) DEFAULT NULL,
  `Accout_no` varchar(15) NOT NULL,
  `Pay_code` varchar(10) DEFAULT NULL,
  `Amount` bigint(20) DEFAULT NULL,
  `uid` int(11) DEFAULT NULL,
  PRIMARY KEY (`Accout_no`),
  KEY `Id` (`Id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `bank` */

insert  into `bank`(`Id`,`Bank`,`IFSC`,`Accout_no`,`Pay_code`,`Amount`,`uid`) values 
(1,'SBI','IBN0003','12445488','8536',100,15),
(2,'SBI','ISBN0017','98564555184','7267',991940,19);

/*Table structure for table `bill` */

DROP TABLE IF EXISTS `bill`;

CREATE TABLE `bill` (
  `B_id` int(11) NOT NULL AUTO_INCREMENT,
  `S_id` int(11) DEFAULT NULL,
  `date` varchar(50) DEFAULT NULL,
  `G_amount` bigint(20) DEFAULT NULL,
  `Status` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`B_id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=latin1;

/*Data for the table `bill` */

insert  into `bill`(`B_id`,`S_id`,`date`,`G_amount`,`Status`) values 
(1,15,'2023-03-05',1174,'paid'),
(2,15,'2023-03-05',750,'paid'),
(3,15,'2023-03-05',375,'finished'),
(4,15,'2023-03-05',375,'pending'),
(5,19,'2023-03-05',8060,'paid');

/*Table structure for table `bill_details` */

DROP TABLE IF EXISTS `bill_details`;

CREATE TABLE `bill_details` (
  `Id` int(11) NOT NULL AUTO_INCREMENT,
  `B_id` int(11) DEFAULT NULL,
  `P_id` int(11) DEFAULT NULL,
  `Qty` int(11) DEFAULT NULL,
  PRIMARY KEY (`Id`),
  KEY `Id` (`Id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=latin1;

/*Data for the table `bill_details` */

insert  into `bill_details`(`Id`,`B_id`,`P_id`,`Qty`) values 
(1,1,10,1),
(2,1,11,2),
(3,1,14,3),
(4,1,13,6),
(5,2,13,10),
(6,3,13,5),
(7,4,13,5),
(8,5,13,4),
(9,5,16,30),
(10,5,15,1);

/*Table structure for table `complaint` */

DROP TABLE IF EXISTS `complaint`;

CREATE TABLE `complaint` (
  `C_id` int(11) NOT NULL AUTO_INCREMENT,
  `id` int(11) DEFAULT NULL,
  `Complaint` varchar(100) DEFAULT NULL,
  `Date` date DEFAULT NULL,
  `Reply` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`C_id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=latin1;

/*Data for the table `complaint` */

insert  into `complaint`(`C_id`,`id`,`Complaint`,`Date`,`Reply`) values 
(1,1,'wewrgffdfs','2022-12-12','sorry'),
(2,2,'Not working','2022-12-04','nanni veendum varika'),
(3,11,'sadffdgh','2022-12-05','asdfgh'),
(4,12,'dsdsds','2022-12-05','dfg'),
(5,13,'fdfd','2022-12-21','asdfgh'),
(6,11,'sdcvb','2022-12-06','asdfgh'),
(7,15,'not working','2023-01-17','pending'),
(8,16,'asdfgh','2023-01-19','iuygtfrd'),
(9,16,'gshd','2023-01-22','pending'),
(10,16,'gshd','2023-01-22','pending'),
(11,16,'gshd','2023-01-22','pending'),
(12,15,'good app','2023-01-22','pending'),
(13,15,'aaaw','2023-01-22','pending'),
(14,15,'aaaw','2023-01-22','pending'),
(15,19,'pwoli','2023-01-22','pending');

/*Table structure for table `feedback` */

DROP TABLE IF EXISTS `feedback`;

CREATE TABLE `feedback` (
  `F_id` int(11) NOT NULL AUTO_INCREMENT,
  `id` int(11) DEFAULT NULL,
  `Feedback` varchar(100) DEFAULT NULL,
  `Date` date DEFAULT NULL,
  PRIMARY KEY (`F_id`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=latin1;

/*Data for the table `feedback` */

insert  into `feedback`(`F_id`,`id`,`Feedback`,`Date`) values 
(1,1,'djhejjk','1970-01-07'),
(2,2,'dguhjdlknjdihj','1970-01-30'),
(3,11,'asdjsbhfjdikd','2022-12-05'),
(4,NULL,'ejhfefkend','2022-12-11'),
(5,2,'sry','2022-12-11'),
(6,2,'sry','2022-12-11'),
(7,2,'sorry','2022-12-18'),
(8,2,'asdfgh','2022-12-29'),
(9,2,'sedrftgh','2022-12-29'),
(10,15,'fy','2023-01-22'),
(11,15,'dyhofj','2023-01-22'),
(12,15,'dyfhsfhjfdjgx','2023-01-22'),
(13,15,'dhsjsk','2023-01-22'),
(14,15,'dgdkkd','2023-01-22'),
(15,15,'fuskdj','2023-01-22'),
(16,15,'ggs','2023-01-22'),
(17,15,'good app','2023-01-22'),
(18,15,'aa','2023-01-22');

/*Table structure for table `login` */

DROP TABLE IF EXISTS `login`;

CREATE TABLE `login` (
  `Id` int(11) NOT NULL AUTO_INCREMENT,
  `Username` varchar(50) DEFAULT NULL,
  `Password` varchar(20) DEFAULT NULL,
  `type` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=latin1;

/*Data for the table `login` */

insert  into `login`(`Id`,`Username`,`Password`,`type`) values 
(1,'admin','123','admin'),
(2,'afwana','456','sales'),
(3,'hdjehd','456','sales'),
(4,'hdjehd','567','sales'),
(5,'hdjehd','678','sales'),
(6,'fkkjf','123','sales'),
(7,'fkkjf','4244','sales'),
(8,'555','123','sales'),
(9,'ed','582572','stock'),
(10,'ed','2442','stock'),
(11,'sss','1234','user'),
(12,'neha','123','user'),
(13,'eee','789','user'),
(14,'hanaa','1234','user'),
(15,'u','u','user'),
(16,'afsal','afsal','user'),
(17,'shamiya','1234567','user'),
(18,'shamiya','1234567','user'),
(19,'Mahroof','7267','user');

/*Table structure for table `product` */

DROP TABLE IF EXISTS `product`;

CREATE TABLE `product` (
  `P_id` int(11) NOT NULL AUTO_INCREMENT,
  `Name` varchar(30) DEFAULT NULL,
  `Type` varchar(30) DEFAULT NULL,
  `Description` varchar(100) DEFAULT NULL,
  `Image` varchar(50) DEFAULT NULL,
  `Quantity` bigint(20) DEFAULT NULL,
  `Price` bigint(20) DEFAULT NULL,
  PRIMARY KEY (`P_id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=latin1;

/*Data for the table `product` */

insert  into `product`(`P_id`,`Name`,`Type`,`Description`,`Image`,`Quantity`,`Price`) values 
(10,'Nutella','Choclate','Dessert','nutella.jpeg',500,269),
(11,'Pepsi','Drinks','Dont Drink its injuries to health','pepsi1.jpg',500,40),
(12,'colgate','Essentials','best product ever','colgate1.jpg',250,35),
(13,'Meri boy','Desserts','average ice cream','meriboy1.jpg',500,75),
(14,'Ring','Fancy','silver with white stone','ring.jpeg',1,125),
(15,'Tunics','Dress','Tunics for Women','dress.jpeg',0,560),
(16,'Elite Cake','Desserts','Elite chocolate Cake','cake.jpeg',1000,240);

/*Table structure for table `purchase_details` */

DROP TABLE IF EXISTS `purchase_details`;

CREATE TABLE `purchase_details` (
  `Id` int(11) DEFAULT NULL,
  `Pm_id` int(11) NOT NULL,
  `P_id` int(11) DEFAULT NULL,
  `Quantity` bigint(20) DEFAULT NULL,
  PRIMARY KEY (`Pm_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `purchase_details` */

/*Table structure for table `purchase_matter` */

DROP TABLE IF EXISTS `purchase_matter`;

CREATE TABLE `purchase_matter` (
  `id` int(11) DEFAULT NULL,
  `S_id` int(11) NOT NULL AUTO_INCREMENT,
  `Date` bigint(20) DEFAULT NULL,
  `Total_Amount` bigint(20) DEFAULT NULL,
  `Status` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`S_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `purchase_matter` */

/*Table structure for table `sales` */

DROP TABLE IF EXISTS `sales`;

CREATE TABLE `sales` (
  `Id` int(11) NOT NULL AUTO_INCREMENT,
  `L_id` int(11) DEFAULT NULL,
  `Name` varchar(50) DEFAULT NULL,
  `Phone` bigint(20) DEFAULT NULL,
  `Email` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=latin1;

/*Data for the table `sales` */

insert  into `sales`(`Id`,`L_id`,`Name`,`Phone`,`Email`) values 
(5,7,'erer454',4542,'frrhj'),
(6,2,'sdd',2345,'uyh'),
(7,1,'haseeb',32456789,'dsfghjk');

/*Table structure for table `stock` */

DROP TABLE IF EXISTS `stock`;

CREATE TABLE `stock` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `p_id` int(11) NOT NULL,
  `quantity` bigint(20) DEFAULT NULL,
  PRIMARY KEY (`id`,`p_id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=latin1;

/*Data for the table `stock` */

insert  into `stock`(`id`,`p_id`,`quantity`) values 
(1,1,6),
(2,2,25),
(3,3,54),
(4,4,100),
(6,5,30),
(7,10,5),
(8,11,25),
(9,13,8);

/*Table structure for table `stock_manager` */

DROP TABLE IF EXISTS `stock_manager`;

CREATE TABLE `stock_manager` (
  `Id` int(11) NOT NULL AUTO_INCREMENT,
  `L_id` int(11) DEFAULT NULL,
  `F_name` varchar(50) DEFAULT NULL,
  `L_name` varchar(50) DEFAULT NULL,
  `Place` varchar(50) DEFAULT NULL,
  `Post` varchar(50) DEFAULT NULL,
  `Pin` bigint(20) DEFAULT NULL,
  `Phone` bigint(20) DEFAULT NULL,
  `Email` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `stock_manager` */

insert  into `stock_manager`(`Id`,`L_id`,`F_name`,`L_name`,`Place`,`Post`,`Pin`,`Phone`,`Email`) values 
(3,12,'neha ','hussain','koduvally','kunnamangalam',673571,8764343211,'as@gh.com');

/*Table structure for table `user` */

DROP TABLE IF EXISTS `user`;

CREATE TABLE `user` (
  `G_id` int(11) NOT NULL AUTO_INCREMENT,
  `L_id` int(11) DEFAULT NULL,
  `Firstname` varchar(50) DEFAULT NULL,
  `lastname` varchar(50) DEFAULT NULL,
  `Phone` bigint(20) DEFAULT NULL,
  `Email` varchar(50) DEFAULT NULL,
  `Place` varchar(50) DEFAULT NULL,
  `Post` varchar(50) DEFAULT NULL,
  `Pin` bigint(20) DEFAULT NULL,
  PRIMARY KEY (`G_id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=latin1;

/*Data for the table `user` */

insert  into `user`(`G_id`,`L_id`,`Firstname`,`lastname`,`Phone`,`Email`,`Place`,`Post`,`Pin`) values 
(1,11,'sad','ddd',4562,'s@gmail.com','sdsd','sfcds',4526),
(2,13,'eee','ee59',94465,'dddf','ghjk','vgbhnjmk',263),
(3,12,'neha','hussain',6798645,'sdfg','dfghf','dfg',5623),
(4,14,'Hanaa','Fathim',8943495241,'hanaafathim909@gmail.com','Vazhakkad ','Vazhakkad',673640),
(5,15,'Afwana ','K P',7736947342,'afwanakp@gmail.com ','Cheruvadi ','Cheruvadi ',673661),
(6,16,'Afsal','Rahman',9747137029,'afsal@gmail.com','Kodiyathur ','kodiyathur',37283),
(7,17,'shamiya','K C',8086123467,'shamiya@gmail.com','Mundumuzhi','Vazhakkad ',673639),
(8,18,'shamiya','K C',8086123467,'shamiya@gmail.com','Mundumuzhi','Vazhakkad ',673639),
(9,19,'muhammed','mahroog',8089964790,'mahrooft270@gmail.com','kayalam','kayalam',673661);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
