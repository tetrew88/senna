"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorReadOnlyError
    target = ProgrammedTaskMonitorTarget()
