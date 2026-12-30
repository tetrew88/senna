"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskReadOnlyError
    target = ProgrammedTaskTarget()
