"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.processMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMetadataError
    target = ProcessTarget()
