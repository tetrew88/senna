"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedChangeServerClientState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeServerClientState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeServerClientState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeServerClientState
    target = ServerClientTarget()
