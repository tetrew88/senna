"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskStateError
    target = ProgrammedTaskTarget()
