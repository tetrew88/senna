"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.programmedTaskAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskAccessError
    target = ProgrammedTaskTarget()
