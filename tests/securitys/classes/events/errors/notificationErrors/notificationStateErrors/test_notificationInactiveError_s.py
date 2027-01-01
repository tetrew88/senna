"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationInactiveError
    target = NotificationTarget()
