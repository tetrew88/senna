"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedProcessNetworkClientMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedProcessNetworkClientMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedProcessNetworkClientMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedProcessNetworkClientMessage
    target = NetworkClientTarget()
