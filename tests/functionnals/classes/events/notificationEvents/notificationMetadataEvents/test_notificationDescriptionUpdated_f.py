"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationDescriptionUpdated
    target = NotificationTarget()
