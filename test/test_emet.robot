*** Settings ***
Library    Browser
Variables  ../config/variables.py

*** Test Cases ***
Open Home And Click About
    New Browser    chromium    headless=False
    New Context
    New Page    ${HOME_URL}

    # Ждём пока элемент появится
    Wait For Elements State    ${ABOUT_MENU}    visible    30s

    # Кликаем
    Click    ${ABOUT_MENU}

    # Ждём пока загрузится новая страница
    Wait For Navigation    load
    Sleep    5s

    # Проверяем, что открылась нужная страница
    ${url}=    Get Url
    Should Contain    ${url}    ${ABOUT_URL_PART}

    Close Browser

*** Test Cases ***
Open Job Board Page
    [Documentation]    Проверяем страницу вакансий
    New Browser    headless=False
    New Page       ${JOB_BOARD_URL}

    # Ждём iframe
    Wait For Elements State    ${JOB_BOARD_IFRAME}    visible    timeout=30s

    # Получаем src iframe
    ${SRC}=    Browser.Get Element Attribute    ${JOB_BOARD_IFRAME}    src
    Should Contain    ${SRC}    JVSTOR04025_CURA

    Close Browser

*** Test Cases ***
Open Contacts Page
    [Documentation]    Проверяем страницу контактов
    New Browser    headless=False
    New Page       ${CONTACT_URL}
    ${TITLE}=      Get Title
    Should Contain    ${TITLE}    Contact
    Close Browser
