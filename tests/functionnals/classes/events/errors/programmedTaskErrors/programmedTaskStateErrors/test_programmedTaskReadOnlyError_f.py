"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskReadOnlyError
    target = ProgrammedTaskTarget()
