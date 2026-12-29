"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorInspected
    target = UserMonitorTarget()
