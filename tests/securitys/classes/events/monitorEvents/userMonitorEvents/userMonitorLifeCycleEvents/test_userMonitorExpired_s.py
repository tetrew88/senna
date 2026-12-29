"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorExpired
    target = UserMonitorTarget()
