"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskDeserialized
    target = ProgrammedTaskTarget()
