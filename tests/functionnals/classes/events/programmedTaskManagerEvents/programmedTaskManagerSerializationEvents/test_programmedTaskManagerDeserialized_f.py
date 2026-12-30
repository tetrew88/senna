"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerDeserialized
    target = ProgrammedTaskManagerTarget()
