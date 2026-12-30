"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.programmedTaskAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskAccessDenied
    target = ProgrammedTaskTarget()
