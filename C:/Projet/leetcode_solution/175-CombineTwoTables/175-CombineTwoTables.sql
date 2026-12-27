-- Last updated: 27/12/2026 11:19:17
# Write your MySQL query statement below
SELECT lastName, firstName, city, state From Person left Join Address on Address.personId = Person.personId 