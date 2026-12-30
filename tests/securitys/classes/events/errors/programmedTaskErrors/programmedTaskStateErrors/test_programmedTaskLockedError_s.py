"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskLockedError
    target = ProgrammedTaskTarget()
