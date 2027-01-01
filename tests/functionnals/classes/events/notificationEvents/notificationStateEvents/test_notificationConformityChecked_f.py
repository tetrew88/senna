"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationConformityChecked
    target = NotificationTarget()
