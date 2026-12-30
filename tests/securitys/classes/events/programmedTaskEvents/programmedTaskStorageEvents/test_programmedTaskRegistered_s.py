"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskRegistered
    target = ProgrammedTaskTarget()
