"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.networkClientStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientStorageError
    target = NetworkClientTarget()
