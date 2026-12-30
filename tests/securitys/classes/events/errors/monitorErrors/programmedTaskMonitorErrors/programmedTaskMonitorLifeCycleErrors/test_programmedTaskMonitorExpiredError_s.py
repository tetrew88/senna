"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.programmedTaskMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorExpiredError
    target = ProgrammedTaskMonitorTarget()
