"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostMetadataEvent
    target = SennaHostTarget()
