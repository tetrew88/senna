"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationDeserialized
    target = NotificationTarget()
