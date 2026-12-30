"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerSaved
    target = ProgrammedTaskManagerTarget()
