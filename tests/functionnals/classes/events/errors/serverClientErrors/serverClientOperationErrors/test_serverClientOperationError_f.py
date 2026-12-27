"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientOperationError
    target = ServerClientTarget()
