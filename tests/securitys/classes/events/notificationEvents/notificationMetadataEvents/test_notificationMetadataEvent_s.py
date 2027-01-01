"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationMetadataEvent
    target = NotificationTarget()
