"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskNotConform
    target = ProgrammedTaskTarget()
