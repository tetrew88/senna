"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedRemoveProgrammedTaskMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProgrammedTaskMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProgrammedTaskMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProgrammedTaskMonitorTag
    target = ProgrammedTaskMonitorTarget()
