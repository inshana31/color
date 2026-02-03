from django.shortcuts import render


def user_form(request):
    # Display the form
    return render(request, 'user.html')

def result(request):
    if request.method == "POST":
        data = request.POST
        name = data.get('name', 'Guest')
        color = data.get('color', 'Unknown')

        return render(request, 'result.html', {
            'name': name,
            'color': color,
            'data': data
        })
    else:
        return render(request, 'user.html')