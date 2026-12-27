"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.serverClientSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientSerializationError
    target = ServerClientTarget()
