"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalHostExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalHostExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalHostExtraData
    target = ExternalHostTarget()
