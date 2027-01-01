"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationTimeToLiveUpdated
    target = NotificationTarget()
