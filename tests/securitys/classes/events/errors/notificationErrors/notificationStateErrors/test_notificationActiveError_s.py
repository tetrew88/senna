"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationActiveError
    target = NotificationTarget()
