"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorStateChanged
    target = UserMonitorTarget()
