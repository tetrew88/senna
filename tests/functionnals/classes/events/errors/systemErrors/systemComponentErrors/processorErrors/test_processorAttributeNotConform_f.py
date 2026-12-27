"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorAttributeNotConform
    target = ProcessorTarget()
