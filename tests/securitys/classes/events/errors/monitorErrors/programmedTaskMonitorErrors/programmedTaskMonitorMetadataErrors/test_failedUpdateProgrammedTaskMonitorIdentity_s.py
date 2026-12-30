"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.failedUpdateProgrammedTaskMonitorIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskMonitorIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskMonitorIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskMonitorIdentity
    target = ProgrammedTaskMonitorTarget()
