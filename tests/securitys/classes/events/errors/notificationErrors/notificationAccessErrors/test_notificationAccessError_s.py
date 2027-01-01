"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.notificationAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationAccessError
    target = NotificationTarget()
