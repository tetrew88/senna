"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerAccessEvent
    target = ProgrammedTaskManagerTarget()
