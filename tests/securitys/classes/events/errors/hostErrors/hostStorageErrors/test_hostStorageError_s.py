"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.hostStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostStorageError
    target = HostTarget()
