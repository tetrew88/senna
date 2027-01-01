"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationExpired
    target = NotificationTarget()
