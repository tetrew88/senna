"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskDeserialized
    target = ProgrammedTaskTarget()
