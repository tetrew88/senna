"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.failedDeserializeNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeNetworkServer
    target = NetworkServerTarget()
