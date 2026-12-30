"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageLockedError
    target = ElementStorageTarget()