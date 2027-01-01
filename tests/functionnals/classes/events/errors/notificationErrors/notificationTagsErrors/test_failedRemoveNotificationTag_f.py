"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedRemoveNotificationTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveNotificationTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveNotificationTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveNotificationTag
    target = NotificationTarget()
