// console.log("hello world")

// const { CloudSnow } = require("lucide-react");

// // var a=12
// // var a=34   redeclare assign and intialization
// // var a = 39
// // console.log(a)


// let a=29
// a=45    redeclare hueni
// console.log(a)

// const a=29
// a=45    redeclare hueni doesnt assign 
// console.log(a)

// a=null
// console.log(typeof(a))

// truthy values
// Value	    Result
// """Hello"""   	Truthy
// """Sonali"""   	Truthy
// 100	           Truthy
// -10        	    Truthy
// 1           	Truthy
// []	          Truthy
// {}     	      Truthy
// """0"""	       Truthy
// false

// Falsy    Values
// false	Falsy
// 0	    Falsy
// -0	     Falsy
// 0n	      Falsy
// """"""	   Falsy
// null     	Falsy
// undefined 	Falsy
// NaN

// a="1234567"
// console.log(typeof(a))
// // b=Number(a)
// // console.log(typeof(b))


// a= false
// b=false
//  c= a|b



// Trenary operator
//   let age=18
//   let a= age>18? "":""

    // nullish operator
// let name = null;

// // let result = name ?? "Sonali";   null and undefined

// console.log(result);
 
// optional chaining
// let detailes ={
//     name:"sonali",
//     address:{city:"bbsr"}
// }
// console.log(detailes.address?.city);
// console.log(detailes.address?.phone);

// rest operator spread operator(...)

// function add(...numbers) {
//     console.log(numbers);
// }

// add(10, 20, 30, 40);

// let arr1 = [10, 20, 30];

// let arr2 = [...arr1, 40, 50];

// console.log(arr2);

// let obj1 = {
//     name: "Sonali",
//     age: 22
// };

// let obj2 = {
    
//     course: "MCA",
//     college: "GITAM"
// };
// let obj3={...obj1,...obj2,city:"bbsr"}

// console.log(obj3);


function a(c,v,...b){
    console.log(b)
    console.log(c)
    console.log(b)
}
a(1,2,3,4)


// let age=18
// DL=True
// if(age>=18){
//     if(DL=true){
        
//     }
//         else
//     {
//             console.log("allowed ")
//     }
// }
// else{
//    console.log("not allowed") 
// }

let age = 22;
let marks = 75;

if (age >= 18) {
    console.log("You are eligible");

    if (marks >= 60) {
        console.log("You passed with good marks");
    } else {
        console.log("You passed");
    }
} else {
    console.log("You are not eligible");
}

let A=5
switch(A){
    case 1:
        console.log("hii")
        break;
    case 2 :
        console.log("byy")
        break;
    default:
    console.log("!!!!!!!!!!!!")
    break;    
}

// let num = -5;

// if (num > 0) {
//     console.log("Positive Number");
// }
// else if (num < 0) {
//     console.log("Negative Number");
// }
// else {
//     console.log("Zero");
// }

let num=5
if (num>0){
    console.log("positive");
}
else if(num<0){
    console.log("negative");
}
else{
    console.log("zero");
}

let a=null
let b=null
c=a
d=b
if(a=b){
    console.log("both are equal");
}
else if(a<b){
    console.log("a is greater than b");
}
else{
    console.log("a is less than b");
}
{
let c=null;
let d=null;
console.log(c??"1")
console.log(d??"1")
}

let a = null;
let b = null;

c = a;
d = b;

if (a == b) {
    console.log("both are equal");
}
else if (a < b) {
    console.log("a is greater than b");
}
else {
    console.log("a is less than b");
}