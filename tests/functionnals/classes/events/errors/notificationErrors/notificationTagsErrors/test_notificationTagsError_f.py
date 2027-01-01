"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.notificationTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationTagsError
    target = NotificationTarget()
