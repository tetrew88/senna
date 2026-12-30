"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedUpdateProgrammedTaskTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskTags
    target = ProgrammedTaskTarget()
