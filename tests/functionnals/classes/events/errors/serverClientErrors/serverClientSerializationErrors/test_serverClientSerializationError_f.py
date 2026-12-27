"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.serverClientSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientSerializationError
    target = ServerClientTarget()
