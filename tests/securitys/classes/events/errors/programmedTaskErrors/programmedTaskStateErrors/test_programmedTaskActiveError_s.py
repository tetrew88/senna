"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskActiveError
    target = ProgrammedTaskTarget()
