"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.failedDeserializeNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeNetworkServer
    target = NetworkServerTarget()
