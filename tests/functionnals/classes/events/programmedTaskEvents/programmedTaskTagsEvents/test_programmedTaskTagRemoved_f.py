"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskTagRemoved
    target = ProgrammedTaskTarget()
