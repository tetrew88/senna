"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerLoaded
    target = ProgrammedTaskManagerTarget()
