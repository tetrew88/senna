"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.programmedTaskMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorExpiredError
    target = ProgrammedTaskMonitorTarget()
