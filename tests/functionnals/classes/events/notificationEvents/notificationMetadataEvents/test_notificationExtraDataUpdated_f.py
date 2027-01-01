"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationExtraDataUpdated
    target = NotificationTarget()
