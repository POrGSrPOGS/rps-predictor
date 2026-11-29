export async function getPrediction(answersQuery, moves) {
    var url;

    if (moves.length == 0) {
        url = `/api/predict?${answersQuery}&rounds=`
    } else {
        url = `/api/predict?${answersQuery}&rounds=${moves.join(",")}`
    }

    console.log(url)
    const response = await fetch(url);
    console.log(response);
    const data = await response.json();
    console.log(await data)
    return await data;
}