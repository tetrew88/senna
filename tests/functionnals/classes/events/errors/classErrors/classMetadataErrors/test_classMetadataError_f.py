"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.classMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassMetadataError
    target = MainClassTarget()
