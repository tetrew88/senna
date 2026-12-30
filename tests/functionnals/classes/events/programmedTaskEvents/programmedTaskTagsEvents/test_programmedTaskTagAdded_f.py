"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskTagAdded
    target = ProgrammedTaskTarget()
