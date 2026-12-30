"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskManagerDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskManagerDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskManagerDescription
    target = ProgrammedTaskManagerTarget()
