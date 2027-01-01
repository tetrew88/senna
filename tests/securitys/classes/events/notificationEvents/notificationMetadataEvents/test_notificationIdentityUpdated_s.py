"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationIdentityUpdated
    target = NotificationTarget()
