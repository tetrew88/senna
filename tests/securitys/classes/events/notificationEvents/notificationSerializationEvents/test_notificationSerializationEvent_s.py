"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationSerializationEvent
    target = NotificationTarget()
