"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedUpdateNotificationTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNotificationTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNotificationTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNotificationTimeToLive
    target = NotificationTarget()
