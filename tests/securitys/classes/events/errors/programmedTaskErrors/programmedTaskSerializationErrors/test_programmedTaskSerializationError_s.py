"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.programmedTaskSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskSerializationError
    target = ProgrammedTaskTarget()
