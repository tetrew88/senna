"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedChangeProtocolPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolPriority
    target = ProtocolTarget()