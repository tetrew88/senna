"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationDisabled
    target = NotificationTarget()
