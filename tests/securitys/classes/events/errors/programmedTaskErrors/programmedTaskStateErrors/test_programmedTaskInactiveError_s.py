"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskInactiveError
    target = ProgrammedTaskTarget()
