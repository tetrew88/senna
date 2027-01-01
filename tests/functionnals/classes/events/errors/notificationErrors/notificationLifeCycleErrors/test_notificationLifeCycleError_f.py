"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.notificationLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationLifeCycleError
    target = NotificationTarget()
