"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerAttributeNotConform
    target = ProgrammedTaskManagerTarget()
