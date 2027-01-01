"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationCreated
    target = NotificationTarget()
