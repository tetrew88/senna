"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostSerializationEvent
    target = HostTarget()
