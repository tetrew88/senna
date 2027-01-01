"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.notificationSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationSerializationError
    target = NotificationTarget()
