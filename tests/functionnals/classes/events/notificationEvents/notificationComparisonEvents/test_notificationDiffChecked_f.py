"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationComparisonEvents.notificationDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationDiffChecked
    target = NotificationTarget()
