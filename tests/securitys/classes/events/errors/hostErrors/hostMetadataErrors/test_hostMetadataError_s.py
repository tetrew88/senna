"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.hostMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostMetadataError
    target = HostTarget()
