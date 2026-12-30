"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.invalidProgrammedTaskManagerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProgrammedTaskManagerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProgrammedTaskManagerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProgrammedTaskManagerChecksum
    target = ProgrammedTaskManagerTarget()
