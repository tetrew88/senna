"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskStorageEvent
    target = ProgrammedTaskTarget()
