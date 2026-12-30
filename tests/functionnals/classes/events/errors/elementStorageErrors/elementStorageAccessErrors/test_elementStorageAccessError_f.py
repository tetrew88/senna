"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.elementStorageAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageAccessError
    target = ElementStorageTarget()