"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationCloned
    target = NotificationTarget()
