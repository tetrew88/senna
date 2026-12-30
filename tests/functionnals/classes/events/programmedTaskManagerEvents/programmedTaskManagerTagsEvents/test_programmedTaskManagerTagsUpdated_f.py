"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerTagsUpdated
    target = ProgrammedTaskManagerTarget()
