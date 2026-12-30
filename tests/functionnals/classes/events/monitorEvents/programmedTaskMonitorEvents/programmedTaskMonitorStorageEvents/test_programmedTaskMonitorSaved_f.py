"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorSaved
    target = ProgrammedTaskMonitorTarget()
