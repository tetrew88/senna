"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskError
    target = ProgrammedTaskTarget()
