"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorReadOnlyError
    target = ProgrammedTaskMonitorTarget()
