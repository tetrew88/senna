"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationEvent
    target = NotificationTarget()
