"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorStateChanged
    target = ProgrammedTaskMonitorTarget()
