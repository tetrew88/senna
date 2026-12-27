"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.failedSerializeServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeServerClient
    target = ServerClientTarget()
