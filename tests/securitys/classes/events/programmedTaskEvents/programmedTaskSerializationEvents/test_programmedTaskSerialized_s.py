"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskSerialized
    target = ProgrammedTaskTarget()
