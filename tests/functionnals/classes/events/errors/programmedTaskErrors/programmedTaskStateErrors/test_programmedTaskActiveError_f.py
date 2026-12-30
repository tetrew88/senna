"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskActiveError
    target = ProgrammedTaskTarget()
