"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMetadataEvent
    target = ProcessTarget()
