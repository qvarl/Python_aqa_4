from anyio import Path
from playwright.sync_api import Page, expect

AVATAR_PATH = Path(__file__).parent.parent / "resources" / "avatar.png"


def test_fill_and_submit_practice_form(page: Page):
    # Тестовые данные
    first_name = "Oleg"
    last_name = "Last"
    email = "ivan.petrov@example.com"
    gender = "Male"
    mobile_number = "9991234567"
    birth_day = "15"
    birth_month = "May"
    birth_year = "1995"
    subjects = ["Maths", "Physics"]
    hobbies = ["Sports", "Reading"]
    address = "123 Main Street, Apt 4B"
    state = "NCR"
    city = "Delhi"

    page.goto("https://demoqa.com/automation-practice-form")

    page.locator("#firstName").fill(first_name)

    page.locator("#lastName").fill(last_name)

    page.locator("#userEmail").fill(email)

    page.locator(f'#genterWrapper [value="{gender}"]').click()

    page.get_by_role("textbox", name='Mobile Number').fill(mobile_number)

    page.locator("#dateOfBirthInput").click()
    expect(page.get_by_role("dialog", name="Choose Date")).to_be_visible()

    page.locator(".react-datepicker__month-select").select_option(label=birth_month)
    page.locator(".react-datepicker__year-select").select_option(label=birth_year)
    page.locator(".react-datepicker__day:not(.react-datepicker__day--outside-month)").get_by_text(
        str(birth_day), exact=True
    ).click()

    for subject in subjects:
        page.locator("#subjectsContainer").click()
        page.locator("#subjectsInput").fill(subject)
        page.get_by_role("option", name=subject).click()

    for hobby in hobbies:
        page.get_by_role("checkbox", name=hobby).click()

    with page.expect_file_chooser() as fc_info:
        page.locator("#uploadPicture").click()
    file_chooser = fc_info.value
    file_chooser.set_files(str(AVATAR_PATH))

    page.get_by_role("textbox", name='Current Address').fill(address)
    page.locator("#state").click()
    page.get_by_role("option", name=state).click()
    page.locator("#city").click()
    page.get_by_role("option", name=city).click()

    page.get_by_role("button", name="Submit").click()
    expect(page.locator("#example-modal-sizes-title-lg")).to_have_text("Thanks for submitting the form")

    submitted_data = {}
    for row in page.locator(".table-responsive tbody tr").all():
        cells = row.locator("td").all_inner_texts()
        submitted_data[cells[0].strip()] = cells[1].strip()

    expected_data = {
        "Student Name": f"{first_name} {last_name}",
        "Student Email": email,
        "Gender": gender,
        "Mobile": mobile_number,
        "Date of Birth": f"{birth_day.zfill(2)} {birth_month},{birth_year}",
        "Subjects": ", ".join(subjects),
        "Hobbies": ", ".join(hobbies),
        "Picture": AVATAR_PATH.name,
        "Address": address,
        "State and City": f"{state} {city}",
    }

    assert submitted_data == expected_data
