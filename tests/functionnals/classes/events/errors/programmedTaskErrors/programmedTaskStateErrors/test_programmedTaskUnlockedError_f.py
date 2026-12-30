"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskUnlockedError
    target = ProgrammedTaskTarget()
