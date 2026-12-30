"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileSerializationEvent
    target = DomicileTarget()