from django.test import TestCase

from .models import Booking, Menu


class BookingTests(TestCase):
    def test_booking_form_saves_a_booking(self):
        response = self.client.post(
            "/book/", {"first_name": "Mona", "reservation_date": "2030-01-01", "reservation_slot": 12}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Booking.objects.get().first_name, "Mona")

    def test_booking_without_a_date_is_not_saved(self):
        self.client.post("/book/", {"first_name": "Mona", "reservation_slot": 12})
        self.assertFalse(Booking.objects.exists())

    def test_bookings_page_escapes_names(self):
        Booking.objects.create(first_name="</script>O'Brien", reservation_date="2030-01-01")
        self.assertNotContains(self.client.get("/bookings/"), "</script>O'Brien")


class MenuItemTests(TestCase):
    def test_menu_item_page_links_its_picture(self):
        item = Menu.objects.create(name="Greek salad", price=12)
        response = self.client.get(f"/menu_item/{item.pk}/")
        self.assertContains(response, "/static/img/menu_items/Greek%20salad.jpg")

    def test_unknown_menu_item_is_not_found(self):
        self.assertEqual(self.client.get("/menu_item/999/").status_code, 404)
