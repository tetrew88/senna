"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationAccessEvent
    target = NotificationTarget()
