"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationConformityChecked
    target = NotificationTarget()
