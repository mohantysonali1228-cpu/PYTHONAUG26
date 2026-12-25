// const greet = (a, b, callback1, callback2) => {
    // console.log("Numbers:", a, b);

    // callback1(a + b);
//     callback2(a * b);
// }

// const greet2 = (c) => {
//     console.log("Addition:", c);
// }

// const greet3 = (d) => {
//     console.log("Multiplication:", d);
// }

// greet(10, 20, greet2, greet3);



// const greet = (a, b, callback1, callback2, callback3, callback4, callback5) => {
//     callback1(a, b);
//     callback2(a, b);
//     callback3(a, b);
//     callback4(a, b);
//     callback5(a, b);
//     console.log("Numbers:", a, b);

// };

// const greet1 = (a, b) => {
//     console.log("Addition:", a + b);
// };

// const greet2 = (a, b) => {
//     console.log("Subtraction:", a - b);
// };

// const greet3 = (a, b) => {
//     console.log("Multiplication:", a * b);
// };

// const greet4 = (a, b) => {
//     console.log("Division:", a / b);
// };

// const greet5 = (a, b) => {
//     console.log("Modulus:", a % b);
// };

// greet(20, 10, greet1, greet2, greet3, greet4, greet5);



const greet = (a, b, callback1, callback2, callback3, callback4, callback5) => {
    callback1(a + b);
    callback2(a - b);
    callback3(a * b);
    callback4(a / b);
    callback5(a % b);
    console.log("Numbers:", a, b);

};

const greet1 = (c) => {
    console.log("Addition:", c);
};

const greet2 = (d) => {
    console.log("Subtraction:", d);
};

const greet3 = (e) => {
    console.log("Multiplication:", e);
};

const greet4 = (f) => {
    console.log("Division:", f);
};

const greet5 = (g) => {
    console.log("Modulus:", g);
};

greet(20, 10, greet1, greet2, greet3, greet4, greet5);

