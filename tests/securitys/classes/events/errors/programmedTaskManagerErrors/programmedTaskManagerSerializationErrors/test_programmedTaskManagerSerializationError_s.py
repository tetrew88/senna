"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.programmedTaskManagerSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerSerializationError
    target = ProgrammedTaskManagerTarget()
