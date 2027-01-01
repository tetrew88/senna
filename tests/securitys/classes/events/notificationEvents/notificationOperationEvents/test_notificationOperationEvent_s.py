"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationOperationEvent
    target = NotificationTarget()
