"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedSaveNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveNotification
    target = NotificationTarget()
