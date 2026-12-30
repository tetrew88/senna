"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerCreated
    target = ProgrammedTaskManagerTarget()
