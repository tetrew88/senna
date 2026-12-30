"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.programmedTaskManagerSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerSerializationError
    target = ProgrammedTaskManagerTarget()
