"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.elementStorageTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageTagsError
    target = ElementStorageTarget()