"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessSerializationEvent
    target = SennaProcessTarget()
