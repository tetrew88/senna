"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.notificationAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationAccessDenied
    target = NotificationTarget()
