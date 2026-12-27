"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientActiveError
    target = ServerClientTarget()
