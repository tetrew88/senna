"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.failedCheckNotificationDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNotificationDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNotificationDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNotificationDiff
    target = NotificationTarget()
