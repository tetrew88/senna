"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationOperationError
    target = NotificationTarget()
