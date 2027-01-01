"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationSourceNameUpdated
    target = NotificationTarget()
