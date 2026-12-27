"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateServerClientSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateServerClientSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateServerClientSourceName
    target = ServerClientTarget()
