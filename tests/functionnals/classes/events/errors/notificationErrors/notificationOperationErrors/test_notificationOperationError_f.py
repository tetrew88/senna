"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationOperationError
    target = NotificationTarget()
