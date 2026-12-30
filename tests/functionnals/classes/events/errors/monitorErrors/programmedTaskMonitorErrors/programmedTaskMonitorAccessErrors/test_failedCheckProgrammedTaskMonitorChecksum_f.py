"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.failedCheckProgrammedTaskMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskMonitorChecksum
    target = ProgrammedTaskMonitorTarget()
