"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerRegistered
    target = ProgrammedTaskManagerTarget()
