create table teachers (
  teacher_id bigint generated always as identity primary key,
  username text not null unique,
  password text not null,
  name text not null,
  created_at timestamptz default now()
);
create table students (
  student_id bigint generated always as identity primary key,
  name text not null,
  face_embedding jsonb,
  voice_embedding jsonb,
  created_at timestamptz default now()
);
create table subjects (
  subject_id bigint generated always as identity primary key,
  subject_code text not null unique,
  name text not null,
  section text,
  teacher_id bigint not null references teachers(teacher_id) on delete cascade,
  created_at timestamptz default now()
);
create table subject_students (
  student_id bigint not null references students(student_id) on delete cascade,
  subject_id bigint not null references subjects(subject_id) on delete cascade,
  primary key (student_id, subject_id)
);
create table attendance_logs (
  log_id bigint generated always as identity primary key,
  student_id bigint not null references students(student_id) on delete cascade,
  subject_id bigint not null references subjects(subject_id) on delete cascade,
  timestamp timestamp not null,
  is_present boolean not null default false
);
alter table teachers enable row level security;
alter table students enable row level security;
alter table subjects enable row level security;
alter table subject_students enable row level security;
alter table attendance_logs enable row level security;
