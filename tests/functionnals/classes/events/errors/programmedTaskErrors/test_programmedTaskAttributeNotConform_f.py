"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskAttributeNotConform
    target = ProgrammedTaskTarget()
