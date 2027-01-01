"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusMetadataEvent
    target = BusTarget()
