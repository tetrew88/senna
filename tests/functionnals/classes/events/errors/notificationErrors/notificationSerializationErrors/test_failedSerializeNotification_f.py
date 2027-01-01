"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.failedSerializeNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeNotification
    target = NotificationTarget()
