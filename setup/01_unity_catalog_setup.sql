CREATE catalog if not exists `retail-dev`;

CREATE schema if not exists `retail-dev`.bronze;
create schema if not exists `retail-dev`.silver;
create schema if not exists `retail-dev`.gold;

create volume if not exists `retail-dev`.bronze.raw_files;
create volume if not exists `retail-dev`.bronze.checkpoints;

