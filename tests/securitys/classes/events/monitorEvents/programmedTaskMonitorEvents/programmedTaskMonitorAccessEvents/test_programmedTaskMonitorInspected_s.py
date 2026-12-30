"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorInspected
    target = ProgrammedTaskMonitorTarget()
