"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationEqualityChecked
    target = NotificationTarget()
