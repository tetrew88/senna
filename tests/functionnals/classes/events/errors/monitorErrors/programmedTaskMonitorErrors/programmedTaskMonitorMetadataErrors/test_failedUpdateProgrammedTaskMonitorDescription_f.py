"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.failedUpdateProgrammedTaskMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskMonitorDescription
    target = ProgrammedTaskMonitorTarget()
