"""extra import"""
import time
import unittest

"""core imports"""
from classes.notifications.notification import *

class Test_notification_f(unittest.TestCase):
    """
        functional testing class of the Notification

            test scenarios:
                1. a notification is sent to another program, which keeps its date and its readers
                2. a notification useless after a short time
    """

    def test_functional_transmission(self):
        notification = Notification(notificationTitle="Téléchargement terminé", notificationText="Le film est prêt", notificationLevel="good", readOnly=False)
        assert notification.add_reader("tetrew") == True
        received = Notification.__init_from_bytes__(notification.to_bytes())
        assert (received == notification, received.uuid, received.instantiationDatetime) == (True, notification.uuid, notification.instantiationDatetime)
        assert (received.is_read("tetrew"), received.is_same(notification)) == (True, True)

    def test_functional_expiration(self):
        notification = Notification(notificationTitle="someone rings", timeToLive=1)
        assert notification.isExpired == False
        time.sleep(1.2)
        assert notification.isExpired == True
