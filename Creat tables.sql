USE master;
GO

-- ?? ?????? ?????? SINGLE USER ???????
IF EXISTS (SELECT name FROM sys.databases WHERE name = N'TelecomDB')
BEGIN
    ALTER DATABASE TelecomDB SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    DROP DATABASE TelecomDB;
END
GO

-- ????? Database ?????
CREATE DATABASE TelecomDB;
GO

USE TelecomDB;
GO

-- ????? ???? Transactions
CREATE TABLE Transactions (
    Transaction_id INT NOT NULL,
    IMSI VARCHAR(15) NOT NULL,
    subscriber_id INT NOT NULL,
    TAC VARCHAR(20) NOT NULL,
    SNR VARCHAR(20) NOT NULL,
    IMEI VARCHAR(20),
    CELL INT NOT NULL,
    LAC INT NOT NULL,
    EVENT_TYPE VARCHAR(5),
    EVENT_TS DATETIME NOT NULL
);

-- ????? ???? Rejected
CREATE TABLE Rejected (
    Rejected_id INT IDENTITY(1,1) PRIMARY KEY,
    Original_record NVARCHAR(MAX),
    File_name NVARCHAR(255),
    Reason NVARCHAR(255),
    Inserted_at DATETIME DEFAULT GETDATE()
);
