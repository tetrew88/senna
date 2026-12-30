"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerEvent
    target = ProgrammedTaskManagerTarget()
