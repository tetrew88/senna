"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationPriorityError
    target = NotificationTarget()
