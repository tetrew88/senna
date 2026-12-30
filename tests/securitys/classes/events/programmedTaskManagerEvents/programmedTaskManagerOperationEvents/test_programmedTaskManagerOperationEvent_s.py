"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerOperationEvent
    target = ProgrammedTaskManagerTarget()
