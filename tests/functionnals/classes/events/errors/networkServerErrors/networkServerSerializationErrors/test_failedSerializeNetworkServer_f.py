"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.failedSerializeNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeNetworkServer
    target = NetworkServerTarget()
