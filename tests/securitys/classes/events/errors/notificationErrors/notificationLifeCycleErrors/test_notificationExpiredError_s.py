"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.notificationExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationExpiredError
    target = NotificationTarget()
