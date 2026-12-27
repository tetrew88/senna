"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.networkClientSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientSerializationError
    target = NetworkClientTarget()
