"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.failedSerializeNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeNetworkServer
    target = NetworkServerTarget()
