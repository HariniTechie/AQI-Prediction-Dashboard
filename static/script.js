// async function predictAQI() {
//   const data = {
//     pm25: document.getElementById('pm25').value,
//     pm10: document.getElementById('pm10').value,
//     no2: document.getElementById('no2').value,
//     co: document.getElementById('co').value,
//     so2: document.getElementById('so2').value,
//     o3: document.getElementById('o3').value
//   };

//   const response = await fetch('/predict', {
//     method: 'POST',
//     headers: {'Content-Type': 'application/json'},
//     body: JSON.stringify(data)
//   });

//   const result = await response.json();
//   document.getElementById('result').innerText =
//     result.aqi ? `Predicted AQI: ${result.aqi}` : `Error: ${result.error}`;
// }




async function predictAQI() {
  const fields = ['pm25', 'pm10', 'no2', 'co', 'so2', 'o3'];
  let data = {};
  let valid = true;
  let resultElement = document.getElementById('result');

  // Basic input validation
  fields.forEach(id => {
    let value = document.getElementById(id).value;
    if (value === '' || isNaN(Number(value))) {
      valid = false;
      document.getElementById(id).style.borderColor = "#ff4455";
    } else {
      document.getElementById(id).style.borderColor = "#aaa";
      data[id] = value;
    }
  });

  if (!valid) {
    resultElement.innerText = "Please enter all required pollutant values!";
    resultElement.style.color = "#ee1616ff";
    return;
  }

  resultElement.innerText = "Predicting AQI...";
  resultElement.style.color = "#e5f8ff";

  const response = await fetch('/predict', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });

  const result = await response.json();
  if (result.aqi !== undefined) {
    resultElement.innerText = `Predicted AQI: ${result.aqi}`;
    resultElement.style.color = "#e5f8ff";
  } else {
    resultElement.innerText = `Error: ${result.error}`;
    resultElement.style.color = "#ff4455";
  }
}
