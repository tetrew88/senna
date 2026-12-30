"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskSaved
    target = ProgrammedTaskTarget()
