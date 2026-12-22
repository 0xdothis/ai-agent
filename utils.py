def generate_content(client, messages):

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages
    )

    return response
