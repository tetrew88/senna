"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.programmedTaskMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMetadataError
    target = ProgrammedTaskTarget()
