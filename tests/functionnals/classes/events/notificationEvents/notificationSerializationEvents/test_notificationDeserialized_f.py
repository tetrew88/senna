"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationDeserialized
    target = NotificationTarget()
