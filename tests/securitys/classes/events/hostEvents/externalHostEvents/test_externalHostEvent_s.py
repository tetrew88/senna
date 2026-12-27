"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostEvent
    target = ExternalHostTarget()
