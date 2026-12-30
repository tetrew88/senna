"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.programmedTaskMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorLifeCycleError
    target = ProgrammedTaskMonitorTarget()
