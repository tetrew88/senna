"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.elementStorageTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageTagsError
    target = ElementStorageTarget()