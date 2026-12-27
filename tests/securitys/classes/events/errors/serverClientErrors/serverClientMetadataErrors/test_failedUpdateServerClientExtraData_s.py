"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateServerClientExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateServerClientExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateServerClientExtraData
    target = ServerClientTarget()
