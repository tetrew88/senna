"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskExtraData
    target = ProgrammedTaskTarget()
