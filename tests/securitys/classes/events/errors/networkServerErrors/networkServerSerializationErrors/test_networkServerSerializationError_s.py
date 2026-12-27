"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.networkServerSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerSerializationError
    target = NetworkServerTarget()
