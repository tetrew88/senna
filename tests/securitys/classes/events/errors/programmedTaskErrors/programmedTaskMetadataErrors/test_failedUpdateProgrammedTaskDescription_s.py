"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskDescription
    target = ProgrammedTaskTarget()
