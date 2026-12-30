"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorLocked
    target = ProgrammedTaskMonitorTarget()
