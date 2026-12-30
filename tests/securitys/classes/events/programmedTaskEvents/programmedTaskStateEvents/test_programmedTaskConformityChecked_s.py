"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskConformityChecked
    target = ProgrammedTaskTarget()
