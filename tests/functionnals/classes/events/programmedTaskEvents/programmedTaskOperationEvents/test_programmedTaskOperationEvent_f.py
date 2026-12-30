"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskOperationEvent
    target = ProgrammedTaskTarget()
