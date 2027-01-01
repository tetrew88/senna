"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.notificationStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationStorageError
    target = NotificationTarget()
