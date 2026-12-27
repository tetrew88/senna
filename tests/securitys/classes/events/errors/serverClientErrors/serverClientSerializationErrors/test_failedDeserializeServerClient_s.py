"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.failedDeserializeServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeServerClient
    target = ServerClientTarget()
