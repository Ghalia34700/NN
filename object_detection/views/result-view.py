<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Result</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 32rem; margin: 3rem auto; padding: 0 1rem; color: #222; }
    img { max-width: 100%; border-radius: 8px; }
    .label { font-size: 3rem; margin: 1rem 0 0; }
    table { width: 100%; border-collapse: collapse; }
    th, td { text-align: left; padding: 0.5rem; border-bottom: 1px solid #ddd; }
  </style>
</head>
<body>
  {# The address of the uploaded photo. #}
  <img src="{{ prediction.image.url }}" alt="Your uploaded photo">

  {# The answer from the neural network. #}
  <h1 class="label">{{ prediction.label }}</h1>
  {# Confidence as a whole number from 0 to 100. #}
  <p>Confidence: {{ prediction.confidence_percent }}%</p>

  {# Builds the address of the URL named "upload". #}
  <p><a href="{% url 'upload' %}">Upload another photo</a></p>

  <h2>Recent predictions</h2>
  <table>
    <thead>
      <tr><th>Label</th><th>Confidence</th><th>When</th></tr>
    </thead>
    <tbody>
      {# Repeats the row once for each recent prediction. #}
      {% for p in history %}
        <tr>
          {# This row's label. #}
          <td>{{ p.label }}</td>
          {# This row's confidence. #}
          <td>{{ p.confidence_percent }}%</td>
          {# The upload time, formatted to be readable. #}
          <td>{{ p.created_at|date:"d M Y, H:i" }}</td>
        </tr>
      {# Ends the loop. #}
      {% endfor %}
    </tbody>
  </table>
</body>
</html>
