"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.networkServerMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerMetadataError
    target = NetworkServerTarget()
