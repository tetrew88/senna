"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.incompatibleNotificationComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleNotificationComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleNotificationComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleNotificationComparison
    target = NotificationTarget()
