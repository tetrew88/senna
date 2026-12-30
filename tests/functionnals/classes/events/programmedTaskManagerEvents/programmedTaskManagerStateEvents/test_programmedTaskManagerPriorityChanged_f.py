"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerPriorityChanged
    target = ProgrammedTaskManagerTarget()
