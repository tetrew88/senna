"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostMetadataEvent
    target = SennaHostTarget()
