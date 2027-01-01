"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationUpdated
    target = NotificationTarget()
