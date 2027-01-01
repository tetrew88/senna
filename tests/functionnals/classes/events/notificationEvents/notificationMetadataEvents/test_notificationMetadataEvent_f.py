"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationMetadataEvent
    target = NotificationTarget()
