"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedRemoveProgrammedTaskManagerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProgrammedTaskManagerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProgrammedTaskManagerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProgrammedTaskManagerTag
    target = ProgrammedTaskManagerTarget()
