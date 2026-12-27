"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostExtraData
    target = HostTarget()
