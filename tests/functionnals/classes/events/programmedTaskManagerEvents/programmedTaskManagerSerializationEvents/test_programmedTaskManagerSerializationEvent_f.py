"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerSerializationEvent
    target = ProgrammedTaskManagerTarget()
