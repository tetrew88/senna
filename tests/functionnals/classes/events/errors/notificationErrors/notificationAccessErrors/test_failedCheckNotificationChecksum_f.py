"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.failedCheckNotificationChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNotificationChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNotificationChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNotificationChecksum
    target = NotificationTarget()
