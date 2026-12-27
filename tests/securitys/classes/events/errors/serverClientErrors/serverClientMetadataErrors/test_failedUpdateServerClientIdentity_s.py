"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateServerClientIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateServerClientIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateServerClientIdentity
    target = ServerClientTarget()
