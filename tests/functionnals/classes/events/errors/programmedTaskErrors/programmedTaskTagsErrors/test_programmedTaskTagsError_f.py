"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.programmedTaskTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskTagsError
    target = ProgrammedTaskTarget()
