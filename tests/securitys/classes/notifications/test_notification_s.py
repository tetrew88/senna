"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationDiffChecked import *
from classes.notifications.notification import *

class Test_notification_s(unittest.TestCase):
    """
        security testing class of the Notification

            test list:
                a title can not write a false line in a log
                a locked notification does not change
                the text is hidden in the comparison of two notifications
    """

    def test_security_false_line(self):
        for name in ["notificationTitle", "notificationSender"]:
            for value in ["a\nERROR false line", "a\r", "a\x1b[31m", "a\u2028b"]:
                with self.assertRaises(TypeError):
                    Notification(**{name: value})

        assert Notification(readOnly=False).add_reader("a\nb") == False

    def test_security_locked(self):
        notification = Notification(notificationTitle="a")
        content = str(notification)
        assert notification.add_reader("tetrew") == notification.update({"notificationTitle": "b"}) == False
        assert str(notification) == content

    def test_security_text_in_diff(self):
        event = NotificationDiffChecked(readOnly=False)
        assert event.compare_instances(Notification(notificationText="secret one"), Notification(notificationText="secret two")) == True
        assert "secret" not in str(event)
