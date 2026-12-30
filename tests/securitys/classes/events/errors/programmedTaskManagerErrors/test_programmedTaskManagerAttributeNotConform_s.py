"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerAttributeNotConform
    target = ProgrammedTaskManagerTarget()
