"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerLoaded
    target = ProgrammedTaskManagerTarget()
