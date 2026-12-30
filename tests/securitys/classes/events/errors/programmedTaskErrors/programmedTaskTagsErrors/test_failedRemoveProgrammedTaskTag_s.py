"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedRemoveProgrammedTaskTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProgrammedTaskTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProgrammedTaskTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProgrammedTaskTag
    target = ProgrammedTaskTarget()
