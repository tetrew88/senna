"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.networkClientMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientMetadataError
    target = NetworkClientTarget()
