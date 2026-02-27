let res = {get : [{route : "light", text : "Light level"}, {route : "color", text : "Current color"}], set : [{route : "color", dataType : "uint32", text : "Set color"}]}

console.log(JSON.stringify(JSON.stringify(res)));
