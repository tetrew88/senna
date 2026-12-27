"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedSaveNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveNetworkClient
    target = NetworkClientTarget()
