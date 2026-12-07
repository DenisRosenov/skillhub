
from django.test import SimpleTestCase

from reviews.forms import ReviewForm


class ReviewFormTests(SimpleTestCase):

    def test_course_field_is_disabled(self):
        form = ReviewForm(
            initial={'course': 'Python Programming for Beginners'}
        )

        self.assertTrue(form.fields['course'].disabled)
        self.assertEqual(
            form['course'].value(),
            'Python Programming for Beginners'
        )

    def test_short_review_is_rejected(self):
        form = ReviewForm(data={
            'rating': 5,
            'comment': 'Too short',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('comment', form.errors)

    def test_valid_review_is_accepted(self):
        form = ReviewForm(data={
            'rating': 5,
            'comment': 'Excellent course with clear explanations.',
        })

        self.assertTrue(form.is_valid())
