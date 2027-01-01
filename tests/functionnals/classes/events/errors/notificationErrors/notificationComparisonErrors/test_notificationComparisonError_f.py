"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.notificationComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationComparisonError
    target = NotificationTarget()
