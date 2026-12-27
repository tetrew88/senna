"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.failedCheckServerClientChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckServerClientChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckServerClientChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckServerClientChecksum
    target = ServerClientTarget()
