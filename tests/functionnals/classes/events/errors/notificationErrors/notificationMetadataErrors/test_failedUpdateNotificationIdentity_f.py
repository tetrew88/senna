"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNotificationIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNotificationIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNotificationIdentity
    target = NotificationTarget()
