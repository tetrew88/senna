"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationUnlocked
    target = NotificationTarget()
