"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.networkServerStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerStorageError
    target = NetworkServerTarget()
