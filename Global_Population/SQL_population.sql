create database topic1;
COLLATE SQL_Latin1_General_CP1_CI_AS;

Use topic1;

CREATE TABLE population_source (
    country nvarchar(50),
    year INT,
    population int
);


Create table dim_year (
	yearid int identity(1,1),
	year int,
);

Create table dim_country (
	countryid int identity(1,1),
	country_name nvarchar(50),
);

Create table fact_population (
	countryid int not null,
	yearid int not null,
	population int not null,
);


Select * from population_source;
Select * from dim_year;
Select * from dim_country;
Select * from fact_population;


Drop table population_source;
Drop table dim_year;
Drop table dim_country;
Drop table fact_population;

