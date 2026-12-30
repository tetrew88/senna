"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskSerializationEvent
    target = ProgrammedTaskTarget()
