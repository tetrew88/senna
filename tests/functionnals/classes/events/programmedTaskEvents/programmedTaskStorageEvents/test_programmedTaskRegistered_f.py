"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskRegistered
    target = ProgrammedTaskTarget()
