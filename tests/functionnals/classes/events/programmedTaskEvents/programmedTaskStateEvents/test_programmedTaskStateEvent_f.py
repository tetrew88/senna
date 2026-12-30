"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskStateEvent
    target = ProgrammedTaskTarget()
