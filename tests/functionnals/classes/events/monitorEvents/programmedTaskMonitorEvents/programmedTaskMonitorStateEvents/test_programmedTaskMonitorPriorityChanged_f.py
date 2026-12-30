"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorPriorityChanged
    target = ProgrammedTaskMonitorTarget()
