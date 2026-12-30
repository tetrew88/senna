"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskNotConform
    target = ProgrammedTaskTarget()
