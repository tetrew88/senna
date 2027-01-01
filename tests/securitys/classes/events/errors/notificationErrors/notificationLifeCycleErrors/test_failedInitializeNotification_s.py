"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedInitializeNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeNotification
    target = NotificationTarget()
