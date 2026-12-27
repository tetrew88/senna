"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.externalHostMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostMetadataError
    target = ExternalHostTarget()
