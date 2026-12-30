"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorInspected
    target = ProgrammedTaskMonitorTarget()
