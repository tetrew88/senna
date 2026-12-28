"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessSerializationEvent
    target = ExternalProcessTarget()
