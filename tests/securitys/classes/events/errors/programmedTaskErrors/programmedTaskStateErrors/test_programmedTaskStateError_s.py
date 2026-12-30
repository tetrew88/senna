"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskStateError
    target = ProgrammedTaskTarget()
