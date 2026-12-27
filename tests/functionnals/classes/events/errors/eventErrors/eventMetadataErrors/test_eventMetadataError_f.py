"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.eventMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMetadataError
    target = EventTarget()
