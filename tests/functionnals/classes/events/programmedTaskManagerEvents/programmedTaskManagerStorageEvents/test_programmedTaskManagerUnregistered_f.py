"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerUnregistered
    target = ProgrammedTaskManagerTarget()
