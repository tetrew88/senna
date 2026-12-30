"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskLifeCycleEvent
    target = ProgrammedTaskTarget()
