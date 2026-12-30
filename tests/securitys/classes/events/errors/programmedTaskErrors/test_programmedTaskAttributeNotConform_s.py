"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskAttributeNotConform
    target = ProgrammedTaskTarget()
