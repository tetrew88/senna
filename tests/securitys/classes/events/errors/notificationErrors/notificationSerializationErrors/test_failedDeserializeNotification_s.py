"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.failedDeserializeNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeNotification
    target = NotificationTarget()
