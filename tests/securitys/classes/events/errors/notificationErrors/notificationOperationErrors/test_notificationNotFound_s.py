"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationNotFound
    target = NotificationTarget()
