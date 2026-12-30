"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskIdentity
    target = ProgrammedTaskTarget()
