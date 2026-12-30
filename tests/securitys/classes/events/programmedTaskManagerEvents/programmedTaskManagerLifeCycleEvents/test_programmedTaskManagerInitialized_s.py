"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerInitialized
    target = ProgrammedTaskManagerTarget()
