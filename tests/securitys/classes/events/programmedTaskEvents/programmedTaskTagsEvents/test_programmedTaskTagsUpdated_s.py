"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskTagsUpdated
    target = ProgrammedTaskTarget()
