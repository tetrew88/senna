"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationStateChanged
    target = NotificationTarget()
