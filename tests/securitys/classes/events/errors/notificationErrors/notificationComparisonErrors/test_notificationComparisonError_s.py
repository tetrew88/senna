"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.notificationComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationComparisonError
    target = NotificationTarget()
