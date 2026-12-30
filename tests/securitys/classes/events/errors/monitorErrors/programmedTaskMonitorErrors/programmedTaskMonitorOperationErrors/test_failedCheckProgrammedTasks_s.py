"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedCheckProgrammedTasks import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTasks_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTasks

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTasks
    target = ProgrammedTaskMonitorTarget()
