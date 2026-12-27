"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.failedDeserializeServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeServerClient
    target = ServerClientTarget()
