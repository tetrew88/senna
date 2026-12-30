"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageStateError
    target = ElementStorageTarget()