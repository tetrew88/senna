"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.programmedTaskManagerMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerMetadataError
    target = ProgrammedTaskManagerTarget()
