"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.invalidProgrammedTaskManagerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProgrammedTaskManagerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProgrammedTaskManagerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProgrammedTaskManagerChecksum
    target = ProgrammedTaskManagerTarget()
