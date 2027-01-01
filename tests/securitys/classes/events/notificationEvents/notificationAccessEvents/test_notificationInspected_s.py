"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationInspected
    target = NotificationTarget()
