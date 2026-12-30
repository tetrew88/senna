"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.invalidProgrammedTaskChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProgrammedTaskChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProgrammedTaskChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProgrammedTaskChecksum
    target = ProgrammedTaskTarget()
