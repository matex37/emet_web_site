*** Settings ***
Library    Browser
Variables  ../config/variables.py

*** Test Cases ***
Open Home And Click About
    New Browser    chromium    headless=False
    New Context
    New Page    ${HOME_URL}

    # Wait for "About"
    Wait For Elements State    ${ABOUT_MENU}    visible    30s

    # Click on about button
    Click    ${ABOUT_MENU}

    # Wait for URL change and contains "about-us"
    Wait For Condition    url    contains    ${ABOUT_URL_PART}    30s

    # Sleep for 5 sec
    Sleep    5s

    # Check URL
    ${url}=    Get Url
    Should Contain    ${url}    ${ABOUT_URL_PART}

    Close Browser

*** Test Cases ***
Open Job Board Page
    New Browser    headless=False
    New Page       ${JOB_BOARD_URL}

    # Wait for iframe
    Wait For Elements State    ${JOB_BOARD_IFRAME}    visible    timeout=30s

    # Get src iframe
    ${SRC}=    Browser.Get Element Attribute    ${JOB_BOARD_IFRAME}    src
    Should Contain    ${SRC}    JVSTOR04025_CURA

    Close Browser

*** Test Cases ***
Open Contacts Page
    New Browser    headless=False
    New Page       ${CONTACT_URL}
    ${TITLE}=      Get Title
    Should Contain    ${TITLE}    Contact
    # Check if open page expected to the test
    ${url}=    Get Url
    Should Contain    ${url}    ${CONTACT_URL}
    Close Browser
