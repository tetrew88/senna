"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerTagsEvent
    target = ProgrammedTaskManagerTarget()
