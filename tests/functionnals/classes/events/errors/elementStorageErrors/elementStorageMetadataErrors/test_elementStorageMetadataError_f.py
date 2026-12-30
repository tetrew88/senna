"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.elementStorageMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageMetadataError
    target = ElementStorageTarget()