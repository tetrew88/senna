"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.failedCheckNotificationEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNotificationEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNotificationEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNotificationEquality
    target = NotificationTarget()
