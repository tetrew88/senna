"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorDisabled
    target = UserMonitorTarget()
