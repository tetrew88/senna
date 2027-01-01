"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.notificationAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationAccessDenied
    target = NotificationTarget()
