"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorNotConform
    target = ProcessorTarget()
