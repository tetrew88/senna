"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationActivated
    target = NotificationTarget()
