(function(w){'use strict';
var S=[
{id:'window-seat',name:'Window Seat',time:'11:48 PM',desc:'The city is still awake. A quiet room above the rain.',rain:[[194,44,293,155],[503,44,293,155],[194,211,293,77],[503,211,293,77],[194,288,141,56],[543,288,253,56]],steam:[[623,362]],lights:[[128,310,165,115,'#efb27e']],objects:[['Lamp',128,287,'light'],['Window',655,130,'view'],['Night desk',438,341,'desk'],['Coffee',622,375,'steam'],['Magazine',738,420,'mag'],['Door',899,310,'next']]},
{id:'rainline',name:'Rainline District',time:'12:17 AM',desc:'Wet pavement, late lights, nowhere you need to be.',rain:[[0,0,960,540]],lights:[[110,245,140,90,'#e37aa9'],[820,256,170,90,'#92dfcb']],street:true,objects:[['Neon',112,244,'light'],['Vending',698,310,'vending'],['Street map',485,275,'map'],['Market',843,305,'next']]},
{id:'corner-store',name:'Corner Store',time:'12:36 AM',desc:'A warm stop on a long, rainy night.',rain:[[50,95,200,140],[259,95,206,140],[50,246,200,120],[259,246,206,120]],lights:[[705,180,210,155,'#b8e4dd']],objects:[['Window',143,185,'view'],['Magazines',389,355,'mag'],['Fridges',705,205,'light'],['Counter',96,337,'counter'],['Exit',235,263,'next']]},
{id:'last-train',name:'Last Train',time:'1:08 AM',desc:'The lights drift past as the city carries you home.',rain:[[78,117,184,202],[284,117,190,202],[495,117,190,202],[706,117,176,202]],lights:[[480,45,395,95,'#f2c4a3']],train:true,objects:[['Window',365,206,'view'],['Seat',130,390,'seat'],['Light',480,35,'light'],['Magazine',747,440,'mag'],['Next stop',480,66,'next']]},
{id:'rooftop',name:'Above the City',time:'1:42 AM',desc:'A skyline of little lights, each with its own story.',rain:[[0,0,960,540]],lights:[[700,155,320,120,'#b18ad1']],roof:true,objects:[['Skyline',480,184,'view'],['Beacon',861,149,'light'],['Bench',399,437,'seat'],['Magazine',485,431,'mag'],['Stairs',721,420,'next']]},
{id:'afterlight-cafe',name:'Afterlight Café',time:'2:03 AM',desc:'Stay for another cup. Morning can wait.',rain:[[34,93,184,150],[230,93,184,150],[426,93,186,150],[34,255,184,100],[230,255,184,100],[426,255,186,100]],steam:[[110,377],[400,415]],lights:[[140,98,125,105,'#f2bb85'],[335,98,125,105,'#f2bb85'],[550,98,125,105,'#f2bb85']],objects:[['Coffee',110,386,'steam'],['Magazine',470,446,'mag'],['Pendant',335,94,'light'],['Window',510,183,'view'],['Radio',743,298,'radio'],['Go home',862,375,'next']]}
];
for(var i=0;i<S.length;i++){S[i].image='assets/'+S[i].id+'.jpg';S[i].issue=i===1?null:i===0?1:i;}
// Six fictional covers: two at the apartment, one each at the other magazine locations.
S[0].issues=[1,2];S[2].issues=[3];S[3].issues=[4];S[4].issues=[5];S[5].issues=[6];S[1].issues=[];
w.LexScenes=S;
})(window);
