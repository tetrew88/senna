"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerStateEvent
    target = ProgrammedTaskManagerTarget()
