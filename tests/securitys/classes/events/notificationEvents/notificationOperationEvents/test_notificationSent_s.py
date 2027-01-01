"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationSent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationSent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationSent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationSent
    target = NotificationTarget()
