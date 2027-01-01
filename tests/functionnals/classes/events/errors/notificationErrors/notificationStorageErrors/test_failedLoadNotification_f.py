"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedLoadNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadNotification
    target = NotificationTarget()
