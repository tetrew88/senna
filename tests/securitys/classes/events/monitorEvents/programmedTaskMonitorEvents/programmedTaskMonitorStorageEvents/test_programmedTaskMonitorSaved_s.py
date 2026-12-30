"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorSaved
    target = ProgrammedTaskMonitorTarget()
