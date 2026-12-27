"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.serverClientAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientAccessError
    target = ServerClientTarget()
