"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.serverClientStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientStorageError
    target = ServerClientTarget()
