"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalHostSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalHostSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalHostSourceName
    target = ExternalHostTarget()
