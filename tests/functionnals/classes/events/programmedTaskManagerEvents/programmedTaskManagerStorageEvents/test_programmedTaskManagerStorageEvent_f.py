"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerStorageEvent
    target = ProgrammedTaskManagerTarget()
