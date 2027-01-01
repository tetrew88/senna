"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationComparisonEvent
    target = NotificationTarget()
