"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerOperationEvent
    target = ProgrammedTaskManagerTarget()
