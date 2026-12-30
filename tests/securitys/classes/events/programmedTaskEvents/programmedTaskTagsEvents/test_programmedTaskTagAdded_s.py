"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskTagAdded
    target = ProgrammedTaskTarget()
