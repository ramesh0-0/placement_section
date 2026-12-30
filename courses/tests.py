from django.test import TestCase
from django.urls import reverse

from .models import Course


class CourseCrudTests(TestCase):
    def setUp(self):
        self.course = Course.objects.create(
            course_name='Python Full Stack',
            trainer_name='Arun',
            duration='3 months',
            course_fee='25000.00',
        )

    def test_course_list(self):
        response = self.client.get(reverse('course_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Python Full Stack')

    def test_course_create(self):
        response = self.client.post(reverse('course_create'), {
            'course_name': 'Django Development',
            'trainer_name': 'Priya',
            'duration': '6 weeks',
            'course_fee': '12000.00',
        })
        self.assertRedirects(response, reverse('course_list'))
        self.assertTrue(Course.objects.filter(course_name='Django Development').exists())

    def test_course_update(self):
        response = self.client.post(
            reverse('course_update', args=[self.course.id]),
            {
                'course_name': 'Django Full Stack',
                'trainer_name': 'Arun',
                'duration': '4 months',
                'course_fee': '30000.00',
            },
        )
        self.assertRedirects(response, reverse('course_list'))
        self.course.refresh_from_db()
        self.assertEqual(self.course.course_name, 'Django Full Stack')

    def test_course_delete(self):
        response = self.client.post(
            reverse('course_delete', args=[self.course.id])
        )
        self.assertRedirects(response, reverse('course_list'))
        self.assertFalse(Course.objects.filter(id=self.course.id).exists())
