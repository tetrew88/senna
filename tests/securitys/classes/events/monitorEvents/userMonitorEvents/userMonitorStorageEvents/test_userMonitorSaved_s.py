"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorSaved
    target = UserMonitorTarget()
