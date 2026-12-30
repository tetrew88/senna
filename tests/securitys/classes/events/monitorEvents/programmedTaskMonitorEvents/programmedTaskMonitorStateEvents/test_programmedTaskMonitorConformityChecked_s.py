"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorConformityChecked
    target = ProgrammedTaskMonitorTarget()
