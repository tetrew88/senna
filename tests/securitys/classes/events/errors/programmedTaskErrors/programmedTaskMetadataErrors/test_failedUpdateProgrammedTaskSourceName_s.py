"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskSourceName
    target = ProgrammedTaskTarget()
