from playwright.sync_api import Page, expect
from models.users import Gender, Subject, City, State, Hobby, User
from datetime import date
from anyio import Path


class RegistrationPage:
    URL = "https://demoqa.com/automation-practice-form"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.first_name = page.locator("#firstName")
        self.last_name = page.locator("#lastName")
        self.email = page.locator("#userEmail")
        self.gender_wrapper = page.locator("#genterWrapper")
        self.mobile = page.get_by_role("textbox", name="Mobile Number")
        self.date_of_birth = page.locator("#dateOfBirthInput")
        self.choose_date = page.get_by_role("dialog", name="Choose Date")
        self.month_selector = page.locator(".react-datepicker__month-select")
        self.year_selector = page.locator(".react-datepicker__year-select")
        self.day_of_month_selector = page.locator(".react-datepicker__day:not(.react-datepicker__day--outside-month)")
        self.subjects_container = page.locator("#subjectsContainer")
        self.subjects_input = page.locator("#subjectsInput")
        self.options = page.get_by_role("option")
        self.upload_picture = page.locator("#uploadPicture")
        self.current_address = page.get_by_role("textbox", name="Current Address")
        self.state = page.locator("#state")
        self.city = page.locator("#city")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.modal_title = page.locator("#example-modal-sizes-title-lg")
        self.modal_rows = page.locator(".table-responsive tbody tr")

    def open(self) -> RegistrationPage:
        self.page.goto(self.URL)
        return self

    def fill_first_name(self, first_name: str) -> RegistrationPage:
        self.first_name.fill(first_name)
        return self

    def fill_last_name(self, last_name: str) -> RegistrationPage:
        self.last_name.fill(last_name)
        return self

    def fill_email(self, email: str) -> RegistrationPage:
        self.email.fill(email)
        return self

    def choice_gender(self, gender: Gender) -> RegistrationPage:
        self.gender_wrapper.locator(f'[value="{gender.value}"]').click()
        return self

    def fill_mobile(self, mobile: str) -> RegistrationPage:
        self.mobile.fill(mobile)
        return self

    def fill_date_of_birth(self, date_of_birth: date) -> RegistrationPage:
        self.date_of_birth.click()
        expect(self.choose_date).to_be_visible()
        self.month_selector.select_option(label=date_of_birth.strftime("%B"))
        self.year_selector.select_option(str(date_of_birth.year))
        self.day_of_month_selector.get_by_text(str(date_of_birth.day), exact=True).click()
        return self

    def choice_subjects(self, subjects: tuple[Subject]) -> RegistrationPage:
        for subject in subjects:
            self.subjects_container.click()
            self.subjects_input.fill(subject)
            self.options.filter(has_text=subject).click()
        return self

    def choice_hobbies(self, hobbies: tuple[Hobby]) -> RegistrationPage:
        for hobby in hobbies:
            self.page.get_by_role("checkbox", name=hobby).click()
        return self

    def fill_picture(self, upload_picture: Path) -> RegistrationPage:
        with self.page.expect_file_chooser() as fc_info:
            self.upload_picture.click()
        file_chooser = fc_info.value
        file_chooser.set_files(str(upload_picture))
        return self

    def fill_current_address(self, current_address: str) -> RegistrationPage:
        self.current_address.fill(current_address)
        return self

    def choice_state(self, state: State) -> RegistrationPage:
        self.state.click()
        self.options.filter(has_text=state).click()
        return self

    def choice_city(self, city: City) -> RegistrationPage:
        self.city.click()
        self.options.filter(has_text=city).click()
        return self

    def click_submit_button(self) -> RegistrationPage:
        self.submit_button.click()
        expect(self.modal_title).to_have_text("Thanks for submitting the form")
        return self

    def assert_user_data(self, user: User)-> RegistrationPage:
        expected_data = {
            "Student Name": f"{user.first_name} {user.last_name}",
            "Student Email": user.email,
            "Gender": user.gender.value,
            "Mobile": user.mobile,
            "Date of Birth": f"{user.birth_date.day:02d} {user.birth_date.strftime('%B')},{user.birth_date.year}",
            "Subjects": ", ".join(s.value for s in user.subjects),
            "Hobbies": ", ".join(h.value for h in user.hobbies),
            "Picture": user.picture_path.name,
            "Address": user.current_address,
            "State and City": f"{user.state.value} {user.city.value}",
        }
        submitted_data = {}
        for row in self.modal_rows.all():
            cells = row.locator("td").all_inner_texts()
            submitted_data[cells[0].strip()] = cells[1].strip()
        assert submitted_data == expected_data
        return self