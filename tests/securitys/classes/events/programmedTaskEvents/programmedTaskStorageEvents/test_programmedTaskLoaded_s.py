"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskLoaded
    target = ProgrammedTaskTarget()
