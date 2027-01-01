"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationDisabled
    target = NotificationTarget()
