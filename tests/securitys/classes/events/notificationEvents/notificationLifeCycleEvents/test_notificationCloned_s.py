"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationCloned
    target = NotificationTarget()
