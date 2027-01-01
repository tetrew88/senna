"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationInitialized
    target = NotificationTarget()
