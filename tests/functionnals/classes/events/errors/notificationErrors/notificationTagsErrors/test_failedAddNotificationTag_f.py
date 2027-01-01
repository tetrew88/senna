"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedAddNotificationTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddNotificationTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddNotificationTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddNotificationTag
    target = NotificationTarget()
