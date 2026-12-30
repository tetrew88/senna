"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskManagerExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskManagerExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskManagerExtraData
    target = ProgrammedTaskManagerTarget()
