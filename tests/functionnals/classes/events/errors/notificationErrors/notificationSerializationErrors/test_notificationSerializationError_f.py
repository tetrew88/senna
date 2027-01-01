"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationSerializationErrors.notificationSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationSerializationError
    target = NotificationTarget()
