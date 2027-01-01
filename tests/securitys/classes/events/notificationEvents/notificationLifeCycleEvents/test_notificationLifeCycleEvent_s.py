"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationLifeCycleEvent
    target = NotificationTarget()
