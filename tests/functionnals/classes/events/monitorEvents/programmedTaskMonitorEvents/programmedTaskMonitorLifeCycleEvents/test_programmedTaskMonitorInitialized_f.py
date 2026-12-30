"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorInitialized
    target = ProgrammedTaskMonitorTarget()
