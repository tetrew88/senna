"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerTagsUpdated
    target = ProgrammedTaskManagerTarget()
