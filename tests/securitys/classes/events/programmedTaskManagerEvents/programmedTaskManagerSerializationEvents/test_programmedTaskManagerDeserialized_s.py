"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerDeserialized
    target = ProgrammedTaskManagerTarget()
