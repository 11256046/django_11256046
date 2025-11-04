from django.shortcuts import render
from django.http import HttpResponse

def hi(request):
    return HttpResponse(
        f'''
<html>
<body>
<h1>台北商業大學<1>
<label>資訊管理系</label>
</body>
</html>
        '''
)
def index(request):
    return render(request, 'index.html')

def index2(request):
    return render(request, 'index2.html')
