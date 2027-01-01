"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationStateError
    target = NotificationTarget()
