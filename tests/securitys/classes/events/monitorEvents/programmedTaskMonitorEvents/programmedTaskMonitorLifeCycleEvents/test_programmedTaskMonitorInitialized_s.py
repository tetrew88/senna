"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorInitialized
    target = ProgrammedTaskMonitorTarget()
