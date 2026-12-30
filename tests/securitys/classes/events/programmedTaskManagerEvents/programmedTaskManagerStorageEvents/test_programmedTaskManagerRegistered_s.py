"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerRegistered
    target = ProgrammedTaskManagerTarget()
