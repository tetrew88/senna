"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.busStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusStorageError
    target = BusTarget()
