"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerSaved
    target = ProgrammedTaskManagerTarget()
