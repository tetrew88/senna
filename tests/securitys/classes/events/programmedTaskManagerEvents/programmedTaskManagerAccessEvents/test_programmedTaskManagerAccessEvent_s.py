"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerAccessEvent
    target = ProgrammedTaskManagerTarget()
