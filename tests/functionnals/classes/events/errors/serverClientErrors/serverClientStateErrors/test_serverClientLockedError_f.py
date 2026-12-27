"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientLockedError
    target = ServerClientTarget()
