"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedRemoveProgrammedTaskManagerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProgrammedTaskManagerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProgrammedTaskManagerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProgrammedTaskManagerTag
    target = ProgrammedTaskManagerTarget()
