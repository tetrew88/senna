"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskManagerIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskManagerIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskManagerIdentity
    target = ProgrammedTaskManagerTarget()
