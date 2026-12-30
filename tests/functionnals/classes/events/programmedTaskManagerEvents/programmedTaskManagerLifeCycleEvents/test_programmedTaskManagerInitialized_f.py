"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerInitialized
    target = ProgrammedTaskManagerTarget()
