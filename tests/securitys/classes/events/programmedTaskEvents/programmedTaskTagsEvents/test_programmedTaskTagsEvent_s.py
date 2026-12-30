"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskTagsEvent
    target = ProgrammedTaskTarget()
