"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationRepeated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationRepeated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationRepeated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationRepeated
    target = NotificationTarget()
