"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskManagerDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskManagerDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskManagerDescription
    target = ProgrammedTaskManagerTarget()
