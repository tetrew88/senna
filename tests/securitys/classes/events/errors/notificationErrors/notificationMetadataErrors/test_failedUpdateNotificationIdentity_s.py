"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNotificationIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNotificationIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNotificationIdentity
    target = NotificationTarget()
