"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorConformityChecked
    target = ProgrammedTaskMonitorTarget()
