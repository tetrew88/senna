"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.busStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusStorageError
    target = BusTarget()
