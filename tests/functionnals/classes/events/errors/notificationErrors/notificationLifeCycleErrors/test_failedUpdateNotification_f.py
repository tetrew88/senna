"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedUpdateNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNotification
    target = NotificationTarget()
