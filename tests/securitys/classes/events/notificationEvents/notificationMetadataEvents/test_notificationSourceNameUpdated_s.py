"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationSourceNameUpdated
    target = NotificationTarget()
