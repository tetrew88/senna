"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.networkClientStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientStorageError
    target = NetworkClientTarget()
