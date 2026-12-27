"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalHostSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalHostSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalHostSourceName
    target = ExternalHostTarget()
