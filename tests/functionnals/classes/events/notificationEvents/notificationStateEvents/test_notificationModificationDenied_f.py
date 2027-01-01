"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationModificationDenied
    target = NotificationTarget()
