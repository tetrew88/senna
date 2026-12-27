"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.classMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassMetadataError
    target = MainClassTarget()
