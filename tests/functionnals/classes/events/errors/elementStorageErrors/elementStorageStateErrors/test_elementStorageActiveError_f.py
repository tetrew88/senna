"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageActiveError
    target = ElementStorageTarget()