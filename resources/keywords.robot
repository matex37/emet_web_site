*** Keywords ***
Login To Site
    Open Browser    https://example.com    chrome
    Input Text      id=username            myuser
    Input Text      id=password            mypass
    Click Button    id=login