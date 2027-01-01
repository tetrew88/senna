"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationReadOnlyError
    target = NotificationTarget()
