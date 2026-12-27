"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorExtraDataUpdated
    target = ProcessorTarget()
