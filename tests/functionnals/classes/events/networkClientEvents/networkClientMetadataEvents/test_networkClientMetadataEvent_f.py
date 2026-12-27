"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientMetadataEvent
    target = NetworkClientTarget()
