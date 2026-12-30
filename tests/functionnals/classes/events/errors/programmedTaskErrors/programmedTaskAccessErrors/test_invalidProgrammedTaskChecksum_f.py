"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.invalidProgrammedTaskChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProgrammedTaskChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProgrammedTaskChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProgrammedTaskChecksum
    target = ProgrammedTaskTarget()
