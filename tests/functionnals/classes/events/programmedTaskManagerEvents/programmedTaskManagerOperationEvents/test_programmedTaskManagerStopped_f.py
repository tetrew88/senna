"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerStopped
    target = ProgrammedTaskManagerTarget()
