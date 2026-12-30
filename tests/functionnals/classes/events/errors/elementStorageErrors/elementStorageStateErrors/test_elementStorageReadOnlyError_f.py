"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageReadOnlyError
    target = ElementStorageTarget()