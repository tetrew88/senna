"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorExpired
    target = ProgrammedTaskMonitorTarget()
