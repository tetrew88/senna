"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorNotConform
    target = ProcessorTarget()
