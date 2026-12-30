"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorStopped
    target = ProgrammedTaskMonitorTarget()
