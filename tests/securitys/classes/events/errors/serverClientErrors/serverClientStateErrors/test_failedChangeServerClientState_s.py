"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedChangeServerClientState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeServerClientState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeServerClientState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeServerClientState
    target = ServerClientTarget()
