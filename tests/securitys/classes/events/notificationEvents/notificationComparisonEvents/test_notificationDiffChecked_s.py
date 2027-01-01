"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationDiffChecked
    target = NotificationTarget()
