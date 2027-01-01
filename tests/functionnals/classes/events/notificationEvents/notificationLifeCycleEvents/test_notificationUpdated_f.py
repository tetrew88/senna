"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationUpdated
    target = NotificationTarget()
