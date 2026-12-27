"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostStateEvent
    target = ExternalHostTarget()
