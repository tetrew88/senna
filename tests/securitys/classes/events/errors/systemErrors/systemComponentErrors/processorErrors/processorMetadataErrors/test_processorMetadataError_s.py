"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.processorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorMetadataError
    target = ProcessorTarget()
