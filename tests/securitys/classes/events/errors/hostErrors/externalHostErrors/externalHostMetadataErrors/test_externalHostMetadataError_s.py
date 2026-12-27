"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.externalHostMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostMetadataError
    target = ExternalHostTarget()
