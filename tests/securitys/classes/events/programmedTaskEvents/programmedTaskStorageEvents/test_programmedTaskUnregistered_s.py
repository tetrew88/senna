"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskUnregistered
    target = ProgrammedTaskTarget()
