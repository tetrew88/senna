"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorUnlocked
    target = ProgrammedTaskMonitorTarget()
