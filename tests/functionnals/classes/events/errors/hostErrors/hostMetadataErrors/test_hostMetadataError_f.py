"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.hostMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostMetadataError
    target = HostTarget()
