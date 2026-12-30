"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskManagerIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskManagerIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskManagerIdentity
    target = ProgrammedTaskManagerTarget()
