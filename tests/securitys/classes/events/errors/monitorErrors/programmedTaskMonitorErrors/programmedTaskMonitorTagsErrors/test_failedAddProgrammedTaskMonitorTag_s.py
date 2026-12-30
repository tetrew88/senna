"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedAddProgrammedTaskMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProgrammedTaskMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProgrammedTaskMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProgrammedTaskMonitorTag
    target = ProgrammedTaskMonitorTarget()
