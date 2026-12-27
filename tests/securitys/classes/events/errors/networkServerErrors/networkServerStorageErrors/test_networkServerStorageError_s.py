"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.networkServerStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerStorageError
    target = NetworkServerTarget()
