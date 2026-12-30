"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerSerializationEvent
    target = ProgrammedTaskManagerTarget()
