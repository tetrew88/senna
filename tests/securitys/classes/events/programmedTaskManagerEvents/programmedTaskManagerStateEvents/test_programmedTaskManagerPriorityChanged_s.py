"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerPriorityChanged
    target = ProgrammedTaskManagerTarget()
