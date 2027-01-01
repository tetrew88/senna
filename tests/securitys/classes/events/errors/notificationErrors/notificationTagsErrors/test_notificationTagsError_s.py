"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.notificationTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationTagsError
    target = NotificationTarget()
