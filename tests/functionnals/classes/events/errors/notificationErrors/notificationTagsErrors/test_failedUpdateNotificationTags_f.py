"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedUpdateNotificationTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNotificationTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNotificationTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNotificationTags
    target = NotificationTarget()
