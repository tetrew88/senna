"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskStorageEvent
    target = ProgrammedTaskTarget()
