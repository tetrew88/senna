"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorCloned
    target = ProgrammedTaskMonitorTarget()
