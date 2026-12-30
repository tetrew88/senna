"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskEvent
    target = ProgrammedTaskTarget()
