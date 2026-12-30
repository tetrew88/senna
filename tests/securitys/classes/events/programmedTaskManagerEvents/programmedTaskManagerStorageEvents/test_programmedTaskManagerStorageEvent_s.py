"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerStorageEvent
    target = ProgrammedTaskManagerTarget()
