"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationEqualityChecked
    target = NotificationTarget()
