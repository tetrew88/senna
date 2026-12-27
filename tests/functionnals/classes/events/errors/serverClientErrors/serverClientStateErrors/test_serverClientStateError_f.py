"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientStateError
    target = ServerClientTarget()
