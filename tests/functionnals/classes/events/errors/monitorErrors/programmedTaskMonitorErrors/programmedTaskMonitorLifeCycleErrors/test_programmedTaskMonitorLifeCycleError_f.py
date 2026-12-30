"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.programmedTaskMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorLifeCycleError
    target = ProgrammedTaskMonitorTarget()
