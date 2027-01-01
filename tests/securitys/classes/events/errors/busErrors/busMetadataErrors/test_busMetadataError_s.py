"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.busMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusMetadataError
    target = BusTarget()
