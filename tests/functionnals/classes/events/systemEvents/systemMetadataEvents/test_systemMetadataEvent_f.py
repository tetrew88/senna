"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMetadataEvent
    target = SystemTarget()
