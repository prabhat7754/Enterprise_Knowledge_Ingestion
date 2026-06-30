from django.shortcuts import render, redirect, get_object_or_404

from .forms import DocumentForm
from .models import Document

from .loader import extract_text
from .splitter import split_text
from .embeddings import create_embeddings
from .vector_store import store_embeddings


def home(request):

    error = ""

    if request.method == "POST":

        form = DocumentForm(request.POST, request.FILES)

        if form.is_valid():

            document = form.save()

            file_path = document.uploaded_file.path

            # Extract Text
            text = extract_text(file_path)

            print("\n========== EXTRACTED TEXT ==========")
            print(text[:1000])

            if not text.strip():

                error = "No readable text found."

            else:

                # Split Text
                chunks = split_text(text)

                print("\n========== CHUNKS ==========")
                print(f"Total Chunks : {len(chunks)}")

                for i, chunk in enumerate(chunks[:5], start=1):
                    print(f"\n------ Chunk {i} ------")
                    print(chunk[:500])

                if len(chunks) == 0:

                    error = "No chunks created."

                else:

                    # Embeddings
                    embeddings = create_embeddings(chunks)

                    print("\n========== EMBEDDINGS ==========")
                    print(embeddings.shape)

                    if len(embeddings) == 0:

                        error = "Embedding generation failed."

                    else:

                        store_embeddings(
                            chunks,
                            embeddings,
                            document.uploaded_file.name
                        )

                        print("\n========== STORED SUCCESSFULLY ==========")

                        return redirect("home")

    else:

        form = DocumentForm()

    documents = Document.objects.all().order_by("-uploaded_at")

    total_documents = Document.objects.count()

    context = {
        "form": form,
        "documents": documents,
        "total_documents": total_documents,
        "error": error,
    }

    return render(request, "home.html", context)


def delete_document(request, document_id):

    document = get_object_or_404(Document, id=document_id)

    document.uploaded_file.delete()

    document.delete()

    return redirect("home")