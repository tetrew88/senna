"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.networkClientMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientMetadataError
    target = NetworkClientTarget()
