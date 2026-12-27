"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.processorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorMetadataError
    target = ProcessorTarget()
