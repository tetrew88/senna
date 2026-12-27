"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorIdentityUpdated
    target = ProcessorTarget()
