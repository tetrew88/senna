"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationTimeToLiveResetted
    target = NotificationTarget()
