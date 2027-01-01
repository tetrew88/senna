"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationError
    target = NotificationTarget()
