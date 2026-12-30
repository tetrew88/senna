"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedRemoveProgrammedTaskMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProgrammedTaskMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProgrammedTaskMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProgrammedTaskMonitorTag
    target = ProgrammedTaskMonitorTarget()
