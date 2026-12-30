"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedUpdateProgrammedTaskManagerTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskManagerTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskManagerTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskManagerTags
    target = ProgrammedTaskManagerTarget()
