"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.failedCheckServerClientChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckServerClientChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckServerClientChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckServerClientChecksum
    target = ServerClientTarget()
