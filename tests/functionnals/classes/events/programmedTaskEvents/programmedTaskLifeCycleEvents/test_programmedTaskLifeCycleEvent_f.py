"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskLifeCycleEvent
    target = ProgrammedTaskTarget()
