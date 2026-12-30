"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskManagerExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskManagerExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskManagerExtraData
    target = ProgrammedTaskManagerTarget()
