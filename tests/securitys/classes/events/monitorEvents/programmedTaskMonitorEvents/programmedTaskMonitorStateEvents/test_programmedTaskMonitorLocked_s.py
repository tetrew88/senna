"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorLocked
    target = ProgrammedTaskMonitorTarget()
