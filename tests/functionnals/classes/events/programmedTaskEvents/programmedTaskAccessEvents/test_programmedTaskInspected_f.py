"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskInspected
    target = ProgrammedTaskTarget()
