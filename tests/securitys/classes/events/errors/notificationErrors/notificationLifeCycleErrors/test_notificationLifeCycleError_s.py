"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.notificationLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationLifeCycleError
    target = NotificationTarget()
