"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskOperationEvent
    target = ProgrammedTaskTarget()
