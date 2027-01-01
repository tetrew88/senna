"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationSerializationEvent
    target = NotificationTarget()
