"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedCheckProgrammedTaskMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskMonitorConformity
    target = ProgrammedTaskMonitorTarget()
