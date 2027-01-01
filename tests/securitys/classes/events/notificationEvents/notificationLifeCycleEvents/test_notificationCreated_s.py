"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationCreated
    target = NotificationTarget()
