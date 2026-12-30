"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedCheckProgrammedTaskMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskMonitorConformity
    target = ProgrammedTaskMonitorTarget()
