"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerLifeCycleEvent
    target = ProgrammedTaskManagerTarget()
