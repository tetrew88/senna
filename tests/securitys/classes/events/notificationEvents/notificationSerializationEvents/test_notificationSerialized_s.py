"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationSerialized
    target = NotificationTarget()
