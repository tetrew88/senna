"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedRemoveProgrammedTaskTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProgrammedTaskTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProgrammedTaskTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProgrammedTaskTag
    target = ProgrammedTaskTarget()
