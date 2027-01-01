"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationUnlockedError
    target = NotificationTarget()
