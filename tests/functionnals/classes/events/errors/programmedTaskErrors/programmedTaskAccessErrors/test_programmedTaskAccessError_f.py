"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.programmedTaskAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskAccessError
    target = ProgrammedTaskTarget()
