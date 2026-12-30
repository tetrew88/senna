"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerLifeCycleEvent
    target = ProgrammedTaskManagerTarget()
