"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.incompatibleNotificationComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleNotificationComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleNotificationComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleNotificationComparison
    target = NotificationTarget()
