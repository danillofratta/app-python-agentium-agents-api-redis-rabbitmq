-- Table: public.tasks

-- DROP TABLE IF EXISTS public.tasks;

CREATE TABLE IF NOT EXISTS public.tasks
(
    user_id uuid NOT NULL,
    task_id uuid NOT NULL,
    status text COLLATE pg_catalog."default",    
    type text COLLATE pg_catalog."default",        
    result text COLLATE pg_catalog."default",    
    updated_at timestamp without time zone,    
    created_at timestamp without time zone DEFAULT now()
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.tasks
    OWNER to admin;