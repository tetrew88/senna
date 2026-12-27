"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentSerializationEvent
    target = SystemComponentTarget()
