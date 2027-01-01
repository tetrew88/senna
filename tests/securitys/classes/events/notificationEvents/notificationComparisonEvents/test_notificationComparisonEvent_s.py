"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationComparisonEvent
    target = NotificationTarget()
