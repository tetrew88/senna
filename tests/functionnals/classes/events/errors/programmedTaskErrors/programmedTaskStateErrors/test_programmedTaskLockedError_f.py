"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskLockedError
    target = ProgrammedTaskTarget()
