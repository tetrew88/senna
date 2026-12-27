"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.eventMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMetadataError
    target = EventTarget()
