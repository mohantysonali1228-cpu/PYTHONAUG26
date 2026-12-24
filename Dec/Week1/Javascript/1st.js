// console.log("hello world")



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


// function a(c,v,...b){
//     console.log(b)
//     console.log(c)
//     console.log(b)
// }
// a(1,2,3,4)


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

// let age = 22;
// let marks = 75;

// if (age >= 18) {
//     console.log("You are eligible");

//     if (marks >= 60) {
//         console.log("You passed with good marks");
//     } else {
//         console.log("You passed");
//     }
// } else {
//     console.log("You are not eligible");
// }

// let A=5
// switch(A){
//     case 1:
//         console.log("hii")
//         break;
//     case 2 :
//         console.log("byy")
//         break;
//     default:
//     console.log("!!!!!!!!!!!!")
//     break;    
// }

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

// let num=5
// if (num>0){
//     console.log("positive");
// }
// else if(num<0){
//     console.log("negative");
// }
// else{
//     console.log("zero");
// }


// {
//     let a = 6;
//     let b = null;

//     let c = a ?? 1;
//     let d = b ?? 1;

//     if (c == d) {
//         console.log("both are equal");
//     }
//     else if (c > d) {
//         console.log("a is greater than b");
//     }
//     else if (c < d) {
//         console.log("a is greater than b");
//     }
//     else {
//         console.log("a is less than b");
//     }
// }


// let a=5
// for(i=1,i<=5;i++)
// {
// console.log(i)
// }
// {
// let a=1;

// while (a<=5) {
// console.log(a);
// a++;
// }

// }


// {
// let i=1;

// do {
// console.log(i);
// i++;
// }while (i<=5);
// }


// nested loop
// for (let i = 1; i <= 5; i++) {

//     for (let j = 1; j <= 5; j++) {
//         console.log(i, j);
//     }
    

// }
// for (let i = 1; i <= 5; i++) {

//     if (i == 3) {
//         break;
//     }

//     console.log(i);
// }

// for (let i = 1; i <= 5; i++) {

//     if (i == 3) {
//         continue;
//     }

//     console.log(i);
// }


// // for in (object)
// {
// let a = {ame:"sonali",
//    age:25
//    
// };

// for (let key in a) {
// console.log(key,user[key]);
// }
// }

// for of loop (Array, )
// {
// let a=["hii",1,3,6,8]
// for (let index of a){
//     console.log(index)
// }
// }
// {
// let  num = 5;

// for (let i = 1; i <= 10; i++) {
//     console.log(num + " x " + i + " = " + (num * i));
// }
// }


// {
// let a = 5
// let b=1
// for(let i=1;i<=a;i++){
//     b=b*i
// }
//  console.log(b)

// }

// Print numbers from 1 to 10

// for (let i = 1; i <= 10; i++) {
//     console.log(i);
// }

// Print numbers from 10 to 1

// for (let i = 10; i >= 1; i--) {
//     console.log(i);
// }

// Print even numbers from 1 to 20

// for (let i = 1; i <= 20; i++) {
//     if (i % 2 === 0) {
//         console.log(i);
//     }
// }

// Print odd numbers from 1 to 20
// for (let i = 1; i <= 20; i++) {
//     if (i % 2 !== 0) {
//         console.log(i);
//     }
// }

// Multiplication table
// let n = 5;

// for (let i = 1; i <= 10; i++) {
//     console.log(`${n} x ${i} = ${n * i}`);
// }

// Sum of numbers from 1 to 10
// let sum = 0;

// for (let i = 1; i <= 10; i++) {
//     sum = sum + i;
// }

// console.log("Sum =", sum);




// Factorial of a number
// let n = 5;
// let fact = 1;

// for (let i = 1; i <= n; i++) {
//     fact = fact * i;
// }

// console.log( fact);

// Reverse a number


// function a(){
//     console.log("hii")
// }
// a()
// {
//  const a = function a(){
//     console.log("hii")
// }
// a()
// }
// {
//  const a = ()=>{
//     console.log("hii")
// }
// a()
// }

// {
//  const a = (a,b)=>{
//     console.log(a+b)
// }
// a(2,4)
// a(6,8)
// a(6,9)
// }



// const Name=(Myname ="sonali") =>{
//     console.log(Myname)
// }
// Name()
// Name("sonali")


// const square=(a)=>{
//         return a*a
// }
// let result=square(7)
// console.log(result)


// function sum(a, b) {
//     return a + b;
// }

// let result = sum(10, 20);

// console.log(result);


// const square=(a)=>{
//         return a*a
// }
// let result=square(7)
// console.log(result)

// function sum (a,b){
//     return a+b;
// let result=sum(8,7)
//     console.log(result)
// }

// const sum = (a) => {
//     let result = 0;
//     for (let i = 1; i <= a; i++) {
//         result = result + i;
//     }
//      return result;
// };

// console.log(sum(8));


// const greet=(name,callback) => {
//     console.log("hii",name)
//     callback()
// }
// const greet2=()=>{
//     console.log("bye",a)
// }
// greet("sundari")

// callback function

// const greet = (name, callback) => {
//     console.log("hii", name)
//     callback("sundara")
// }

// const greet2 = (a) => {
//     console.log("bye",a)
// }

// greet("sundari", greet2)



const mul = (a) => {
    return (b) => {
        return a * b;
    };
};

const double = mul(5);
console.log(double(4));

(()=>{
    console.log("sonali")
})()


// Anonoumous function (without  function name )

// setTimeout(() =>{
//     console.log("hii")

// },5000);




// const greet = (a,b,callback1,callback2) => {
//     console.log("addition", name)
//     callback1(a+b)
//     callback2(a*b)
// }

// const greet2 = (a) => {
//     console.log("add",c,d)
// }
// const greet3 =(b) =>{
//     console.log("mul ",a,b)

// }
// greet("", greet2,greet3)



const greet = (a, b, callback1, callback2) => {
    console.log("Numbers:", a, b);

    callback1(a + b);
    callback2(a * b);
}

const greet2 = (result) => {
    console.log("Addition:", result);
}

const greet3 = (result) => {
    console.log("Multiplication:", result);
}

greet(10, 20, greet2, greet3);