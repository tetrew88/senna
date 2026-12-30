"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileSerializationEvent
    target = DomicileTarget()