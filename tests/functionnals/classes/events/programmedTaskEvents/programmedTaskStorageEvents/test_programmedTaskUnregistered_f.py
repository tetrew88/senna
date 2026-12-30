"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskUnregistered
    target = ProgrammedTaskTarget()
