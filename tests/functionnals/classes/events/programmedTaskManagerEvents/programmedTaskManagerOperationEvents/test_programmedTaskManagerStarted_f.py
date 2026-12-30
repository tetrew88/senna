"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerStarted
    target = ProgrammedTaskManagerTarget()
