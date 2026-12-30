"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageUnlockedError
    target = ElementStorageTarget()