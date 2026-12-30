"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedCheckProgrammedTasks import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTasks_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTasks

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTasks
    target = ProgrammedTaskMonitorTarget()
