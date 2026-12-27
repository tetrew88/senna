"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientInactiveError
    target = ServerClientTarget()
