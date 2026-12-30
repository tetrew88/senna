"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerNotConform
    target = ProgrammedTaskManagerTarget()
