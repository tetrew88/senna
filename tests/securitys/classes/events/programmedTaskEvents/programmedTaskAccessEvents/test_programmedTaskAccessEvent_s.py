"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskAccessEvent
    target = ProgrammedTaskTarget()
