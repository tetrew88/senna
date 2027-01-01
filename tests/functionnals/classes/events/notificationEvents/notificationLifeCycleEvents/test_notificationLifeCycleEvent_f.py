"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationLifeCycleEvent
    target = NotificationTarget()
