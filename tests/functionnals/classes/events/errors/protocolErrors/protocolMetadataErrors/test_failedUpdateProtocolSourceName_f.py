"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolSourceName
    target = ProtocolTarget()