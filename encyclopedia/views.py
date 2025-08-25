from django.shortcuts import render

from . import util
import random
import markdown2

def convert_to_html(content):
    if content is None:
        return ""
    return markdown2.markdown(content)


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    entry_title = util.get_entry(title)

    if entry_title is None:
        return render(request, "encyclopedia/index.html",{
            "entries": util.list_entries(),
            "message": "The requested page was not found. Please choose from the list of available pages."
        })
    else:
        html_content = convert_to_html(entry_title)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "entry": html_content
        })
    
def search(request):
    if request.method == "GET":
        query = request.GET.get("q", '')
        entry_title = util.get_entry(query)
        if entry_title is not None:
            html_content = convert_to_html(entry_title)
            return render(request, "encyclopedia/entry.html", {
                "title": query,
                "entry": html_content
            })
        else:
            results = []
            for entry in util.list_entries():
                if query.lower() in entry.lower():
                    results.append(entry)
            return render(request, "encyclopedia/search.html", {
                "title": query,
                "entries": results,
                "message": "No results found." if not results else ""
            })

def new_page(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        if util.get_entry(title) is None:
            util.save_entry(title, content)
            html_content = convert_to_html(content)
            return render(request, "encyclopedia/entry.html", {
                "title": title,
                "entry": html_content
            })
        else:
            return render(request, "encyclopedia/new_page.html", {
                "message": "An entry with this title already exists. Please choose a different title."
            })
    return render(request, "encyclopedia/new_page.html")

def edit_entry(request, title):
    if request.method == "POST":
        content = request.POST.get("content")
        util.save_entry(title, content)
        html_content = convert_to_html(content)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "entry": html_content
        })
    else:
        entry_content = util.get_entry(title)
        return render(request, "encyclopedia/edit_page.html", {
            "title": title,
            "content": entry_content
        })

def random_page(request):
    entries = util.list_entries()
    random_entry = random.choice(entries)
    entry_content = util.get_entry(random_entry)
    html_content = convert_to_html(entry_content)
    return render(request, "encyclopedia/entry.html", {
        "title": random_entry,
        "entry": html_content
    })

