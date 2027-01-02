"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceOperationEvents.personPreferenceOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceOperationEvent
    target = PersonPreferenceTarget()
