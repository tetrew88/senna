"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedAddProgrammedTaskManagerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProgrammedTaskManagerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProgrammedTaskManagerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProgrammedTaskManagerTag
    target = ProgrammedTaskManagerTarget()
