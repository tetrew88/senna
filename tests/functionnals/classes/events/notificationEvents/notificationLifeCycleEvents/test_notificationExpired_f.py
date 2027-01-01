"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationExpired
    target = NotificationTarget()
