"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationTagsUpdated
    target = NotificationTarget()
