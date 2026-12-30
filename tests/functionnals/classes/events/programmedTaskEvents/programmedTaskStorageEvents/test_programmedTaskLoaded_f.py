"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskLoaded
    target = ProgrammedTaskTarget()
