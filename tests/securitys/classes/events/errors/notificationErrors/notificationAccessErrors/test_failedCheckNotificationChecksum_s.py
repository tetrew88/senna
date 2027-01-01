"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.failedCheckNotificationChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNotificationChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNotificationChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNotificationChecksum
    target = NotificationTarget()
