"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerConformityChecked
    target = ProgrammedTaskManagerTarget()
