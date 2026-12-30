"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskActionNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskActionNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskActionNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskActionNotFound
    target = ProgrammedTaskTarget()
