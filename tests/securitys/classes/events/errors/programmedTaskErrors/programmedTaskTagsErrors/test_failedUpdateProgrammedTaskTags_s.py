"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedUpdateProgrammedTaskTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskTags
    target = ProgrammedTaskTarget()
