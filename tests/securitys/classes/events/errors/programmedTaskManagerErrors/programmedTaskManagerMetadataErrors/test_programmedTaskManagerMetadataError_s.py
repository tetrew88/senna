"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.programmedTaskManagerMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerMetadataError
    target = ProgrammedTaskManagerTarget()
