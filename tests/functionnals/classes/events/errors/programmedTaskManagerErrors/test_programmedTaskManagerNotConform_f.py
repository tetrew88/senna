"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerNotConform
    target = ProgrammedTaskManagerTarget()
