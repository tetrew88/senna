"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorCloned
    target = ProgrammedTaskMonitorTarget()
