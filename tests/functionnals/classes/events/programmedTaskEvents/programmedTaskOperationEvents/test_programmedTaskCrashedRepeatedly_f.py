"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashedRepeatedly import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskCrashedRepeatedly_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskCrashedRepeatedly

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskCrashedRepeatedly
    target = ProgrammedTaskTarget()
