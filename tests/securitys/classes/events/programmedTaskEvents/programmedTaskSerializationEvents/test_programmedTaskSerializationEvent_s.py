"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskSerializationEvent
    target = ProgrammedTaskTarget()
