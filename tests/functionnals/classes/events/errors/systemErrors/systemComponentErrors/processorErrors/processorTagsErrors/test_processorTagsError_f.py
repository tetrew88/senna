"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.processorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorTagsError
    target = ProcessorTarget()
