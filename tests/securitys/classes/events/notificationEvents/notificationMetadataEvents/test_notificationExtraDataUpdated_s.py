"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationExtraDataUpdated
    target = NotificationTarget()
