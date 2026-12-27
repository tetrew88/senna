"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientRefused
    target = ServerClientTarget()
