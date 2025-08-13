from django.shortcuts import render, redirect


posts=[
    {'id':1, 'title':'Первый пост', 'content':'Что-то в первом посте'},
    {'id':2, 'title':'Второй пост', 'content':'Что-то во втором посте'},
    {'id':3, 'title':'Третий пост', 'content':'Что-то в третьем посте'},
]

def post_list(request):
    return render(request, 'post_list.html', {'post':posts})

def post_detail(request, post_id):
    post=next((i for i in posts if i['id']==post_id), None)
    return render(request, 'post_detail.html', {'post':post})

def post_create(request):
    if request.method == 'POST':
        new_post={
            'id':len(posts)+1,
            'title':request.POST.get('title'),
            'content':request.POST.get('content')
        }
        posts.append(new_post)
        return redirect('post_list')
    return render(request, 'post_create.html')

def post_redacted(request, post_id):
    post=next((i for i in posts if i['id']==post_id), None)
    if request.method == 'POST':
        post=next((i for i in posts if i['id']==post_id), None)
        redacted_title={'title':request.POST.get('title')}
        new_title=post['title']=redacted_title['title']
        redacted_content={'content':request.POST.get('content')}
        new_content=post['content']=redacted_content['content']
        return redirect('post_list')
    return render(request, 'post_redacted.html', {'post':post})