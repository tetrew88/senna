"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedChangeProtocolPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProtocolPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProtocolPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProtocolPriority
    target = ProtocolTarget()