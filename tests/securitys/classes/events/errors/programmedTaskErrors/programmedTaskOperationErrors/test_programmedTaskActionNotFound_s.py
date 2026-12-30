"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskActionNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskActionNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskActionNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskActionNotFound
    target = ProgrammedTaskTarget()
