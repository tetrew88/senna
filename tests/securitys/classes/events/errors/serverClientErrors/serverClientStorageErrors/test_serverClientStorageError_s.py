"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.serverClientStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientStorageError
    target = ServerClientTarget()
