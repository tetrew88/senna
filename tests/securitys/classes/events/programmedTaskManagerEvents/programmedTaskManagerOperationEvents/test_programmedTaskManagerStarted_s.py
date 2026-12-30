"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerStarted
    target = ProgrammedTaskManagerTarget()
