"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.failedCheckProgrammedTaskMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskMonitorChecksum
    target = ProgrammedTaskMonitorTarget()
