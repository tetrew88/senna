"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedCreateNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateNotification
    target = NotificationTarget()
