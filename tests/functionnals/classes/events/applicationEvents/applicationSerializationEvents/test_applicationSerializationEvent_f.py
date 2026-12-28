"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationSerializationEvent
    target = ApplicationTarget()
