from pyscript import document

def average(event=None):
    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)
    num3 = float(document.getElementById("num3").value)
    num4 = float(document.getElementById("num4").value)

    avg = (num1 + num2 + num3 + num4) / 4

    document.getElementById("average").innerText = "Average: " + str(avg)

    result = document.getElementById("result")

    if avg >= 75 and avg <= 100:
        result.innerText = "Passed!"
        result.style.color = "green"

    elif avg < 75 and avg >= 0:
        result.innerText = "Failed..."
        result.style.color = "red"

    else:
        result.innerText = "Invalid Input"
        result.style.color = "black"


def clear(event=None):
    document.getElementById("num1").value = ""
    document.getElementById("num2").value = ""
    document.getElementById("num3").value = ""
    document.getElementById("num4").value = ""

    document.getElementById("average").innerText = ""
    document.getElementById("result").innerText = ""

