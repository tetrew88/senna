"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskTagRemoved
    target = ProgrammedTaskTarget()
