"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedAddProgrammedTaskTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProgrammedTaskTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProgrammedTaskTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProgrammedTaskTag
    target = ProgrammedTaskTarget()
