"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.processorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTagsError
    target = ProcessorTarget()
