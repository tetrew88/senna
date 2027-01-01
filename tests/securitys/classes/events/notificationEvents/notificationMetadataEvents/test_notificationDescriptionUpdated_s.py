"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationDescriptionUpdated
    target = NotificationTarget()
