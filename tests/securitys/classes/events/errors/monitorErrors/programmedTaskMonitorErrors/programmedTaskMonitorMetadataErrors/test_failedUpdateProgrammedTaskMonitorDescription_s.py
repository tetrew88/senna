"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.failedUpdateProgrammedTaskMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskMonitorDescription
    target = ProgrammedTaskMonitorTarget()
