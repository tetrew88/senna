"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskUnlockedError
    target = ProgrammedTaskTarget()
