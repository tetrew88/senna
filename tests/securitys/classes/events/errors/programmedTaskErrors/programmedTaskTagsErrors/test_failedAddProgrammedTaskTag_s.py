"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedAddProgrammedTaskTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProgrammedTaskTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProgrammedTaskTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProgrammedTaskTag
    target = ProgrammedTaskTarget()
