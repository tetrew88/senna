"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.programmedTaskAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskAccessDenied
    target = ProgrammedTaskTarget()
