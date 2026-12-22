<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Cat or Dog?</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 32rem; margin: 3rem auto; padding: 0 1rem; color: #222; }
    form { border: 2px dashed #bbb; border-radius: 8px; padding: 1.5rem; }
    input { display: block; max-width: 100%; margin-bottom: 1rem; }
    button { padding: 0.6rem 1.2rem; border: 0; border-radius: 6px; background: #2457c5; color: #fff; font-size: 1rem; cursor: pointer; }
  </style>
</head>

<body>
  <h1>Cat or Dog?</h1>
  <p>Upload a photo and a neural network will tell you whether it shows a cat or a dog.</p>

  <form method="post" enctype="multipart/form-data">
    {# Adds a hidden security token. Django rejects the form without it. #}
    {% csrf_token %}
    <label for="image">Choose a photo</label>
    <input type="file" id="image" name="image" accept="image/*" required>
    <button type="submit">Classify photo</button>
  </form>
</body>

</html>
