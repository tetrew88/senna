"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.invalidNotificationChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidNotificationChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidNotificationChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidNotificationChecksum
    target = NotificationTarget()
