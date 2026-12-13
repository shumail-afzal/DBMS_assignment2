var d=db.getSiblingDB('ecommerce_db');
var pipelines={
city_delay:[{$match:{status:'Delivered',actual_days:{$type:'number'},promised_days:{$type:'number'}}},{$set:{late:{$cond:[{$gt:['$actual_days','$promised_days']},1,0]}}},{$group:{_id:'$city',delivered:{$sum:1},late:{$sum:'$late'},avg_days:{$avg:'$actual_days'}}},{$set:{late_pct:{$multiply:[100,{$divide:['$late','$delivered']}]}}},{$sort:{late_pct:-1}}],
category_performance:[{$group:{_id:'$category',orders:{$sum:1},delivered:{$sum:{$cond:[{$eq:['$status','Delivered']},1,0]}},cancelled:{$sum:{$cond:[{$eq:['$status','Cancelled']},1,0]}},revenue:{$sum:{$cond:[{$eq:['$status','Delivered']},'$order_amount',0]}},cancelled_value:{$sum:{$cond:[{$eq:['$status','Cancelled']},'$order_amount',0]}}}},{$set:{cancel_pct:{$multiply:[100,{$divide:['$cancelled','$orders']}]}}},{$sort:{revenue:-1}}],
monthly_sales:[{$match:{status:'Delivered'}},{$group:{_id:{$dateToString:{format:'%Y-%m',date:'$order_date',timezone:'UTC'}},revenue:{$sum:'$order_amount'}}},{$sort:{_id:1}}]};
for(var name in pipelines){print(name);printjson(d.orders_clean.aggregate(pipelines[name]).toArray());d.orders_clean.aggregate([...pipelines[name],{$out:name}]).toArray();}
