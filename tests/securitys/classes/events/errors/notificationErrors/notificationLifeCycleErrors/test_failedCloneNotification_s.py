"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedCloneNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneNotification
    target = NotificationTarget()
