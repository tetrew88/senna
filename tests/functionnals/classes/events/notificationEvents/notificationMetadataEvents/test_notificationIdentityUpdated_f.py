"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationIdentityUpdated
    target = NotificationTarget()
