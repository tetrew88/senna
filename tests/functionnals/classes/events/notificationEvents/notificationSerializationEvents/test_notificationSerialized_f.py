"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationSerialized
    target = NotificationTarget()
