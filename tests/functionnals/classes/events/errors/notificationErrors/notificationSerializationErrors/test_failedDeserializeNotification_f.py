"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.failedDeserializeNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeNotification
    target = NotificationTarget()
