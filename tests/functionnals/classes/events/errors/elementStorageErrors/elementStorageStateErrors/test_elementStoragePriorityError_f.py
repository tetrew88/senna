"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStoragePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStoragePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStoragePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStoragePriorityError
    target = ElementStorageTarget()