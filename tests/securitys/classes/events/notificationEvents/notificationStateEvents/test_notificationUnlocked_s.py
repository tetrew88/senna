"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationUnlocked
    target = NotificationTarget()
