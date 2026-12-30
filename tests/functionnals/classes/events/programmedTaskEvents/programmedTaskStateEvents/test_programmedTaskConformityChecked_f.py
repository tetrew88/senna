"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskConformityChecked
    target = ProgrammedTaskTarget()
