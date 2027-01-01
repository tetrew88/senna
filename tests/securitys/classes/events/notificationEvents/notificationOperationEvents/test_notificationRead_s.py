"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationRead
    target = NotificationTarget()
