"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskError
    target = ProgrammedTaskTarget()
