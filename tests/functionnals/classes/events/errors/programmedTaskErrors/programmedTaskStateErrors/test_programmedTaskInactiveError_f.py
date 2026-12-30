"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskInactiveError
    target = ProgrammedTaskTarget()
