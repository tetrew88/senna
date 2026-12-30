"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorStopped
    target = ProgrammedTaskMonitorTarget()
