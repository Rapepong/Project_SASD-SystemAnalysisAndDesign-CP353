-- =====================================================================
--  สคริปต์เริ่มต้นของ PostgreSQL ใน Docker (รันอัตโนมัติครั้งแรกครั้งเดียว ตอนที่ volume ยังว่าง)
--  ทำงานเหมือนที่เราทำเองใน pgAdmin:
--    database/1_create_database.sql  -> Docker สร้าง database "gamestore" ให้แล้ว (POSTGRES_DB)
--                                       ที่นี่จึงสร้างแค่ role และยกความเป็นเจ้าของ database ให้
--    database/2_create_tables.sql    -> รันทั้งไฟล์ด้วย \i
-- =====================================================================

-- รหัสผ่านต้องตรงกับ database/1_create_database.sql และ connection string ของ API
CREATE ROLE gamestore_app LOGIN ENCRYPTED PASSWORD 'GameStore01f2e2fa';
ALTER DATABASE gamestore OWNER TO gamestore_app;

\connect gamestore
\i /sql/2_create_tables.sql
