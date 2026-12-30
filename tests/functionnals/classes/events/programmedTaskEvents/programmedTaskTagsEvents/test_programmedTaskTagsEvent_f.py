"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskTagsEvent
    target = ProgrammedTaskTarget()
