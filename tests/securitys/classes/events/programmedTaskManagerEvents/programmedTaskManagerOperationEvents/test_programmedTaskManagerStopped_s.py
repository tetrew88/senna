"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerStopped
    target = ProgrammedTaskManagerTarget()
