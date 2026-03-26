# Write your MySQL query statement below
select player_id, event_date as first_login
from Activity a1
where a1.event_date = (select min(event_date) from Activity a2
where a1.player_id =  a2.player_id)