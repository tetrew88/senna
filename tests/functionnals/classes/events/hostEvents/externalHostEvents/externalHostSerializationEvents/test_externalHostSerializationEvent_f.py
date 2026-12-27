"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostSerializationEvent
    target = ExternalHostTarget()
