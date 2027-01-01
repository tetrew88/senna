"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationLockedError
    target = NotificationTarget()
