"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStoragePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStoragePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStoragePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStoragePriorityError
    target = ElementStorageTarget()