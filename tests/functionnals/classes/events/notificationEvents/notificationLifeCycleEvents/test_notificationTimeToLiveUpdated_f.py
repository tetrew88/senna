"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationTimeToLiveUpdated
    target = NotificationTarget()
