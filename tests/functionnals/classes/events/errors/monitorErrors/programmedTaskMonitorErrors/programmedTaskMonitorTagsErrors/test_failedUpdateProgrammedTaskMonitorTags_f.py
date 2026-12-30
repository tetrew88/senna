"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedUpdateProgrammedTaskMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskMonitorTags
    target = ProgrammedTaskMonitorTarget()
