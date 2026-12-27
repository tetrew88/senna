"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.networkServerMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerMetadataError
    target = NetworkServerTarget()
