"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientNotFound
    target = ServerClientTarget()
