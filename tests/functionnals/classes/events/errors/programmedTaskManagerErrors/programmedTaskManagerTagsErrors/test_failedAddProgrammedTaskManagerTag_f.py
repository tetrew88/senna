"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedAddProgrammedTaskManagerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProgrammedTaskManagerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProgrammedTaskManagerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProgrammedTaskManagerTag
    target = ProgrammedTaskManagerTarget()
