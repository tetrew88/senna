"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerSerializationEvent
    target = NetworkServerTarget()
