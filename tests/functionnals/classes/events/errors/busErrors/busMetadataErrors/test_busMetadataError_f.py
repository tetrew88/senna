"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.busMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusMetadataError
    target = BusTarget()
