"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.hostSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostSerializationError
    target = HostTarget()
