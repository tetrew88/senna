"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageInactiveError
    target = ElementStorageTarget()