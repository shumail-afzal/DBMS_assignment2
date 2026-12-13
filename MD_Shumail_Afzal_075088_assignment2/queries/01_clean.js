var d=db.getSiblingDB('ecommerce_db');
var fields={order_date:{$convert:{input:'$order_date',to:'date',onError:null,onNull:null}}};
for(var f of ['order_id','promised_days','actual_days']) fields[f]={$convert:{input:'$'+f,to:'int',onError:null,onNull:null}};
fields.order_amount={$convert:{input:'$order_amount',to:'double',onError:null,onNull:null}};
d.orders_raw.aggregate([{$set:fields},{$out:'orders_clean'}]).toArray();
printjson({raw:d.orders_raw.countDocuments(),clean:d.orders_clean.countDocuments(),duplicates:d.orders_clean.aggregate([{$group:{_id:'$order_id',n:{$sum:1}}},{$match:{n:{$gt:1}}}]).toArray(),invalid:d.orders_clean.countDocuments({$or:[{order_id:null},{order_date:null},{order_amount:null},{order_amount:{$lte:0}},{promised_days:{$nin:[3,4,5,6]}},{city:{$nin:['Delhi','Mumbai','Bengaluru','Pune']}},{category:{$nin:['Electronics','Fashion','Home','Beauty']}},{status:{$nin:['Delivered','Cancelled']}},{status:'Delivered',actual_days:{$nin:[1,2,3,4,5,6,7,8,9]}},{status:'Cancelled',actual_days:{$ne:null}}]})});
