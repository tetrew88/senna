"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationPriorityChanged
    target = NotificationTarget()
