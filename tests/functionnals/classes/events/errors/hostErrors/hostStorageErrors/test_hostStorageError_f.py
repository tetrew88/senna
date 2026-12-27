"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.hostStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostStorageError
    target = HostTarget()
