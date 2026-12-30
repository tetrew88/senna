"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskPriorityError
    target = ProgrammedTaskTarget()
