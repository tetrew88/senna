"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedChangeServerClientPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeServerClientPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeServerClientPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeServerClientPriority
    target = ServerClientTarget()
