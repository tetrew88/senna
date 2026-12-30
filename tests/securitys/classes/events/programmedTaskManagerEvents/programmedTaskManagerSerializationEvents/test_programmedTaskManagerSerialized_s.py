"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerSerialized
    target = ProgrammedTaskManagerTarget()
