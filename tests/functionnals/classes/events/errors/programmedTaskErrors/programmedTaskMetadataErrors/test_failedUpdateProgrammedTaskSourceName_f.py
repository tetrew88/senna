"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskSourceName
    target = ProgrammedTaskTarget()
