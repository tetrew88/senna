"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorStopped
    target = UserMonitorTarget()
