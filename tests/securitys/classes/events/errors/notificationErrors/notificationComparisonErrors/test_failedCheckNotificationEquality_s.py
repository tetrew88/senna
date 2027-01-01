"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.failedCheckNotificationEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNotificationEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNotificationEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNotificationEquality
    target = NotificationTarget()
