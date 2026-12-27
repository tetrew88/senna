"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalHostExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalHostExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalHostExtraData
    target = ExternalHostTarget()
