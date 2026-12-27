"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientError
    target = ServerClientTarget()
