"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorPriorityChanged
    target = UserMonitorTarget()
