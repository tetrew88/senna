"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.programmedTaskMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMetadataError
    target = ProgrammedTaskTarget()
