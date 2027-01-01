"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationRead import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationRead_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationRead

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationRead
    target = NotificationTarget()
