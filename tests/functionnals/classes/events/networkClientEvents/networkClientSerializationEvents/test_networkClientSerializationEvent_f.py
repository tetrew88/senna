"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientSerializationEvent
    target = NetworkClientTarget()
