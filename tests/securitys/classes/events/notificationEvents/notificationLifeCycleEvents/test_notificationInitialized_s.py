"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationInitialized
    target = NotificationTarget()
