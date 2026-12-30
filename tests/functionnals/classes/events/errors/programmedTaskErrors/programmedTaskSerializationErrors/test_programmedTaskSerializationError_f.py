"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.programmedTaskSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskSerializationError
    target = ProgrammedTaskTarget()
