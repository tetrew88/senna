"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorCloned
    target = UserMonitorTarget()
