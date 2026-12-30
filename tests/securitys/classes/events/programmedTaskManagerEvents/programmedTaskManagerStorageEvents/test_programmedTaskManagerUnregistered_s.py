"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerUnregistered
    target = ProgrammedTaskManagerTarget()
