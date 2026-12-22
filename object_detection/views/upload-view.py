from django.shortcuts import render, redirect

from ..ml.classifier import classify_image
from ..models.prediction import Prediction


def upload_view(request):
    if request.method == "POST" and request.FILES.get("image"):
        # save the brain needs the photo to exist as a file on disk.
        prediction = Prediction(image=request.FILES["image"])
        prediction.save()

        # ask the brain.
        label, confidence = classify_image(prediction.image.path)

        # put the answer into the same row and save again.
        prediction.label = label
        prediction.confidence = confidence
        prediction.save()

        # go to the result page for this row.
        return redirect("result", pk=prediction.pk)

    # No photo yet: show the empty form.
    return render(request, "object_detection/upload.html")
