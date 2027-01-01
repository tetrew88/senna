"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationRepeated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationRepeated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationRepeated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationRepeated
    target = NotificationTarget()
