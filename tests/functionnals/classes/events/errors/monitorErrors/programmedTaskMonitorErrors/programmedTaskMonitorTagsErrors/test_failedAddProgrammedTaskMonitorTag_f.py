"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedAddProgrammedTaskMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProgrammedTaskMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProgrammedTaskMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProgrammedTaskMonitorTag
    target = ProgrammedTaskMonitorTarget()
