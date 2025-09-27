USE TelecomDB;
GO

INSERT INTO Transactions (Transaction_id, IMSI, subscriber_id, TAC, SNR, IMEI, CELL, LAC, EVENT_TYPE, EVENT_TS)
VALUES
(1, '310120265', 12345, '49015420', '323751', '490154203237518', 123, 12, '1', '2020-01-16 07:45:43'),
(2, '310120266', 67890, '35693803', '123456', '356938035643809', 456, 34, '2', '2020-01-16 08:00:00');

INSERT INTO Rejected (Original_record, File_name, Reason)
VALUES
('156, ,490154203237518,123,12,1,2020-01-16 07:45:43', 'sample.csv', 'IMSI is NULL'),
('157,310120267, , , , ,2020-01-16 07:50:00', 'sample.csv', 'Invalid IMEI');
