"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.elementStorageMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageMetadataError
    target = ElementStorageTarget()