"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.invalidNotificationChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidNotificationChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidNotificationChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidNotificationChecksum
    target = NotificationTarget()
