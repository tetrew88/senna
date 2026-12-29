"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorConformityChecked
    target = UserMonitorTarget()
