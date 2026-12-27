"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.failedSerializeServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeServerClient
    target = ServerClientTarget()
