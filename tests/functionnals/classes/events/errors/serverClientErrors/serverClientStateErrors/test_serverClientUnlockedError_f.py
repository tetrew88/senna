"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientUnlockedError
    target = ServerClientTarget()
