"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskSerialized
    target = ProgrammedTaskTarget()
