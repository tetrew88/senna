"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.failedCheckNotificationDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNotificationDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNotificationDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNotificationDiff
    target = NotificationTarget()
