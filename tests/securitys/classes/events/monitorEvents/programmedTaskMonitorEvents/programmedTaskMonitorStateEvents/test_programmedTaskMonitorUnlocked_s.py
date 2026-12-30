"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorUnlocked
    target = ProgrammedTaskMonitorTarget()
