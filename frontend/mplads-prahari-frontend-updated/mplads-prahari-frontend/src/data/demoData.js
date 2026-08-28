export const projects=[
{id:102,name:"Community Health Centre Renovation",state:"Tamil Nadu",district:"Chennai",mp:"MP Demo 01",agency:"District Works Agency",vendor:"Vendor A",amount:4200000,spent:3650000,status:"Ongoing",risk:87},
{id:118,name:"Community Health Centre Renovation",state:"Tamil Nadu",district:"Chennai",mp:"MP Demo 02",agency:"District Works Agency",vendor:"Vendor A",amount:4100000,spent:3920000,status:"Ongoing",risk:82},
{id:145,name:"Village Road Improvement",state:"Karnataka",district:"Mysuru",mp:"MP Demo 03",agency:"Rural Works Agency",vendor:"Vendor B",amount:1800000,spent:1750000,status:"Completed",risk:29},
{id:176,name:"School Building Repair",state:"Kerala",district:"Kochi",mp:"MP Demo 04",agency:"Education Works Agency",vendor:"Vendor C",amount:2700000,spent:3100000,status:"Ongoing",risk:91},
{id:203,name:"Drinking Water Facility",state:"Andhra Pradesh",district:"Vijayawada",mp:"MP Demo 05",agency:"Water Works Agency",vendor:"Vendor D",amount:1500000,spent:850000,status:"Delayed",risk:72},
{id:241,name:"Rural Library Construction",state:"Maharashtra",district:"Pune",mp:"MP Demo 06",agency:"District Works Agency",vendor:"Vendor E",amount:3300000,spent:2100000,status:"In Progress",risk:44},
{id:266,name:"Solar Street Lighting",state:"Tamil Nadu",district:"Madurai",mp:"MP Demo 07",agency:"Urban Works Agency",vendor:"Vendor F",amount:1200000,spent:500000,status:"Ongoing",risk:38}
];
export const alerts=[
{type:"Cost Anomaly",project:176,severity:"HIGH",text:"Expenditure is above the sanctioned amount."},
{type:"Possible Duplicate",project:118,severity:"HIGH",text:"Very similar work detected in the same district."},
{type:"Delay Risk",project:203,severity:"MEDIUM",text:"Project timeline indicates elevated delay risk."},
{type:"Vendor Concentration",project:102,severity:"MEDIUM",text:"Vendor appears repeatedly across related works."}
];
export const trend=[{m:"Jan",v:18},{m:"Feb",v:25},{m:"Mar",v:22},{m:"Apr",v:31},{m:"May",v:38},{m:"Jun",v:35}];