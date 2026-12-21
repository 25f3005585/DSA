/**
 * @param {Array} arr
 * @param {number} depth
 * @return {Array}
 */

const recursion = (arr, newArr, current, allowed) => {
    if (current <= allowed) {
        for (let i = 0; i < arr.length; i++) {
            if (typeof arr[i] == "number") {
                newArr.push(arr[i])
            } else {
                recursion(arr[i], newArr, current + 1, allowed)
            }
        }
    } else {
        newArr.push(arr)
    }

}

var flat = function (arr, n) {
    const newArr = []

    for (let i = 0; i < arr.length; i++) {
        if (typeof arr[i] == "number") {
            newArr.push(arr[i])
        } else {
            recursion(arr[i], newArr, 1, n)
        }
    }

    return newArr
};