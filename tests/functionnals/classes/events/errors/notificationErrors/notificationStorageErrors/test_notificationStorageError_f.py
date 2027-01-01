"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.notificationStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationStorageError
    target = NotificationTarget()
