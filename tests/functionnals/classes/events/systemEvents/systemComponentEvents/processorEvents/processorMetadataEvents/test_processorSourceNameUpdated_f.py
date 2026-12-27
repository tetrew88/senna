"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorSourceNameUpdated
    target = ProcessorTarget()
