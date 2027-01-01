"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationLockedError
    target = NotificationTarget()
