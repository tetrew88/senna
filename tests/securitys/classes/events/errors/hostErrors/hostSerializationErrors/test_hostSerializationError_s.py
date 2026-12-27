"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.hostSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostSerializationError
    target = HostTarget()
