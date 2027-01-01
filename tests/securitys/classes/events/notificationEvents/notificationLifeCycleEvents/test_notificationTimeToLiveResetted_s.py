"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationTimeToLiveResetted
    target = NotificationTarget()
