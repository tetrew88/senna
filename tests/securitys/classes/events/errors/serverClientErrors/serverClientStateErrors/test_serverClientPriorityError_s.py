"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientPriorityError
    target = ServerClientTarget()
