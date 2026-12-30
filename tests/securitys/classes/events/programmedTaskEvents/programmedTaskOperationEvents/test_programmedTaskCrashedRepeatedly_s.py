"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashedRepeatedly import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskCrashedRepeatedly_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskCrashedRepeatedly

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskCrashedRepeatedly
    target = ProgrammedTaskTarget()
