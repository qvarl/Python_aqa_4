from models import users
from pages.registration_page import RegistrationPage
from playwright.sync_api import Page


def test_fill_and_submit_practice_form(page: Page) -> None:
    student = users.student
    registration_page = RegistrationPage(page)
    (
        registration_page
        .open()
        .fill_first_name(student.first_name)
        .fill_last_name(student.last_name)
        .fill_email(student.email)
        .choice_gender(student.gender)
        .fill_mobile(student.mobile)
        .fill_date_of_birth(student.birth_date)
        .choice_subjects(student.subjects)
        .choice_hobbies(student.hobbies)
        .fill_picture(student.picture_path)
        .fill_current_address(student.current_address)
        .choice_state(student.state)
        .choice_city(student.city)
        .click_submit_button()
        .assert_user_data(student)
    )
