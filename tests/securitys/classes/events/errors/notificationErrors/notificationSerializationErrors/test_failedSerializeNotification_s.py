"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.failedSerializeNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeNotification
    target = NotificationTarget()
