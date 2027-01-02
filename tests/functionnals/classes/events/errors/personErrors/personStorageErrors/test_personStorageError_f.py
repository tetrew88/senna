"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.personStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonStorageError
    target = PersonTarget()
