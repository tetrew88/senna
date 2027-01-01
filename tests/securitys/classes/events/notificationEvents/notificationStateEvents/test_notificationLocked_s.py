"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationLocked
    target = NotificationTarget()
