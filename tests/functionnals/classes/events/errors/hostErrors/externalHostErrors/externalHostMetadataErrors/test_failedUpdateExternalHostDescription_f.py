"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalHostDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalHostDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalHostDescription
    target = ExternalHostTarget()
