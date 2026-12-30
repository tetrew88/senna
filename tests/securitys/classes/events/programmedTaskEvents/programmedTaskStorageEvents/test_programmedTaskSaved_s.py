"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskSaved
    target = ProgrammedTaskTarget()
